"""Hybrid freeze detector (v3): silence duration + VAD speech probability + lexical cues.

A *freeze* is a pause in which the speaker appears to be stuck looking for a
word, as opposed to a natural pause (breath, emphasis, end of sentence).

Signals
-------
silence_s
    Seconds since the end of the last transcribed word.
speech_prob
    Speech probability from the neural VAD (Silero) over the most recent
    window, in [0, 1]. ``None`` means no neural VAD is available, and the
    detector falls back to lexical-only mode (the old v2 behaviour, minus
    the "no verb" rule, which was removed: see ADR-0004).
recent_words
    The last words of the user's speech, most recent last.

Bands (all thresholds uncalibrated, see ADR-0004 and hypothesis H-02)
-----
silence < natural_pause_s            -> never a freeze
speech_prob > speaking_prob          -> not a freeze (speech is ongoing)
search phrase ("come si chiama"...)  -> freeze from natural_pause_s
natural_pause_s .. long_pause_s      -> freeze if lexically incomplete
                                        AND speech_prob < quiet_prob
silence >= long_pause_s              -> freeze if lexically incomplete
                                        OR speech_prob > interrupted_prob
"""

from __future__ import annotations

import unicodedata
from dataclasses import dataclass, field
from enum import Enum
from typing import Iterable, Optional, Sequence


class Decision(str, Enum):
    NATURAL = "natural"
    FREEZE = "freeze"


@dataclass(frozen=True)
class Word:
    text: str
    start_s: float
    end_s: float


# Italian function words that rarely end a complete utterance.
ARTICLES = frozenset(
    "il lo la i gli le l un uno una un' l'".split()
)
PREPOSITIONS = frozenset(
    "di a da in con su per tra fra "
    "del dello della dei degli delle "
    "al allo alla ai agli alle "
    "dal dallo dalla dai dagli dalle "
    "nel nello nella nei negli nelle "
    "sul sullo sulla sui sugli sulle".split()
)
CONJUNCTIONS = frozenset(
    "e ed o oppure ma però perché che quando se mentre cioè "
    "quindi allora poi dunque".split()
)
FILLERS = frozenset(
    "eh ehm mh mmh uhm ah boh beh insomma tipo coso praticamente "
    "diciamo vabbè".split()
)
INCOMPLETE_ENDINGS = ARTICLES | PREPOSITIONS | CONJUNCTIONS | FILLERS

# Multi-word expressions the speaker uses while searching for a word.
SEARCH_PHRASES = (
    "come si chiama",
    "come si dice",
    "non mi viene",
    "non ricordo",
    "non mi ricordo",
    "aspetta",
    "quello lì",
    "quella lì",
    "coso",
)


def normalize(token: str) -> str:
    """Lower-case, strip surrounding punctuation, normalise apostrophes (NFC)."""
    token = unicodedata.normalize("NFC", token.lower().replace("’", "'"))
    token = token.strip(" .,;:!?…\"«»()[]")
    if token.endswith("'"):  # "l'" "un'" keep the apostrophe form
        return token
    return token.strip("'")


@dataclass(frozen=True)
class DetectorConfig:
    natural_pause_s: float = 0.8
    long_pause_s: float = 1.5
    speaking_prob: float = 0.75
    quiet_prob: float = 0.45
    interrupted_prob: float = 0.25
    buffer_words: int = 10


@dataclass
class Assessment:
    decision: Decision
    reason: str
    incomplete: bool = False
    search_phrase: Optional[str] = None


@dataclass
class FreezeDetector:
    config: DetectorConfig = field(default_factory=DetectorConfig)
    _buffer: list = field(default_factory=list)

    # -- buffer management ------------------------------------------------
    def add_words(self, words: Iterable[str]) -> None:
        for w in words:
            n = normalize(w)
            if n:
                self._buffer.append(n)
        overflow = len(self._buffer) - self.config.buffer_words
        if overflow > 0:
            del self._buffer[:overflow]

    def reset(self) -> None:
        self._buffer.clear()

    @property
    def buffer(self) -> Sequence[str]:
        return tuple(self._buffer)

    # -- lexical analysis -------------------------------------------------
    def lexically_incomplete(self) -> bool:
        if not self._buffer:
            return False
        last = self._buffer[-1]
        if last in INCOMPLETE_ENDINGS:
            return True
        # Elided article glued to nothing, e.g. "l'" transcribed alone.
        return last.endswith("'")

    def search_phrase(self) -> Optional[str]:
        tail = " ".join(self._buffer[-5:])
        for phrase in SEARCH_PHRASES:
            if tail.endswith(phrase):
                return phrase
        return None

    # -- decision ---------------------------------------------------------
    def assess(self, silence_s: float, speech_prob: Optional[float] = None) -> Assessment:
        c = self.config
        if not self._buffer:
            return Assessment(Decision.NATURAL, "nothing said yet")
        if silence_s < c.natural_pause_s:
            return Assessment(Decision.NATURAL, "pause shorter than natural_pause_s")
        if speech_prob is not None and speech_prob > c.speaking_prob:
            return Assessment(Decision.NATURAL, "VAD hears ongoing speech")

        incomplete = self.lexically_incomplete()
        phrase = self.search_phrase()

        if phrase is not None:
            return Assessment(Decision.FREEZE, f"search phrase '{phrase}'", incomplete, phrase)

        if silence_s < c.long_pause_s:
            quiet = speech_prob is None or speech_prob < c.quiet_prob
            if incomplete and quiet:
                return Assessment(Decision.FREEZE, "incomplete utterance, quiet", incomplete)
            return Assessment(Decision.NATURAL, "medium pause, no strong evidence", incomplete)

        interrupted = speech_prob is not None and speech_prob > c.interrupted_prob
        if incomplete or interrupted:
            why = "incomplete utterance" if incomplete else "speech was recently interrupted"
            return Assessment(Decision.FREEZE, f"long pause, {why}", incomplete)
        return Assessment(Decision.NATURAL, "long pause after a complete utterance", incomplete)

    def is_freeze(self, silence_s: float, speech_prob: Optional[float] = None) -> bool:
        return self.assess(silence_s, speech_prob).decision is Decision.FREEZE
