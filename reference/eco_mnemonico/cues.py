"""Cue ladder: the smallest sufficient cue, escalated only while the freeze lasts.

Levels (see ADR-0005)
------
1  ECHO      the last fragment the user said ("...al mercato ho incontrato...")
2  CATEGORY  the category of the likely word ("il vicino")
3  ONSET     the first sound of the word ("Ma...")
4  WORD      the whole word

Levels 2-4 need a candidate word. In this reference implementation the
candidate comes ONLY from the personal vocabulary entered by the user and
their family, matched against recent context. A language model may later
propose a category (never a whole word); that is out of scope here.

Delays between levels are uncalibrated placeholders (hypothesis H-06).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import IntEnum
from typing import Optional, Sequence

from .detector import SEARCH_PHRASES, normalize

VOWELS = set("aeiouàèéìòù")


class Level(IntEnum):
    ECHO = 1
    CATEGORY = 2
    ONSET = 3
    WORD = 4


@dataclass(frozen=True)
class VocabularyEntry:
    word: str
    category: str
    context: tuple = ()  # words that make this entry likely, e.g. ("mercato", "vicino")


@dataclass(frozen=True)
class Cue:
    level: Level
    text: str


def italian_onset(word: str) -> str:
    """First syllable-ish onset: consonants up to and including the first vowel.

    "Mario" -> "Ma", "Stefania" -> "Ste", "Anna" -> "A", "Gianni" -> "Gia".
    A crude approximation, good enough for a cue; real syllabification is H-09.
    """
    low = word.lower()
    for i, ch in enumerate(low):
        if ch in VOWELS:
            # "gi"/"ci" before another vowel is a spelling of one sound:
            # keep the next vowel too ("Gianni" -> "Gia", but "Ciro" -> "Ci").
            if ch == "i" and i > 0 and low[i - 1] in "gc" and i + 1 < len(low) and low[i + 1] in VOWELS:
                return word[: i + 2]
            return word[: i + 1]
    return word


@dataclass
class CueLadder:
    vocabulary: Sequence[VocabularyEntry] = ()
    echo_words: int = 4
    delays_s: tuple = (0.0, 1.5, 3.0, 4.5)  # seconds after freeze onset for levels 1..4
    _given: set = field(default_factory=set)

    def candidate(self, recent_words: Sequence[str]) -> Optional[VocabularyEntry]:
        """Best vocabulary entry by overlap between its context and recent words."""
        recent = {normalize(w) for w in recent_words}
        best, best_score = None, 0
        for entry in self.vocabulary:
            score = len(recent & {normalize(c) for c in entry.context})
            if score > best_score:
                best, best_score = entry, score
        return best

    def level_for(self, freeze_elapsed_s: float) -> Level:
        level = Level.ECHO
        for lvl, delay in zip(Level, self.delays_s):
            if freeze_elapsed_s >= delay:
                level = lvl
        return level

    def cue(self, freeze_elapsed_s: float, recent_words: Sequence[str]) -> Optional[Cue]:
        """Cue to give now, or None if nothing new should be said."""
        target = self.level_for(freeze_elapsed_s)
        entry = self.candidate(recent_words)
        # Without a vocabulary candidate we never go past the echo.
        if entry is None:
            target = Level.ECHO
        if target in self._given:
            return None
        self._given.add(target)

        if target is Level.ECHO:
            tail = self._echo_source(recent_words)[-self.echo_words:]
            return Cue(Level.ECHO, "…" + " ".join(tail) + "…") if tail else None
        if target is Level.CATEGORY:
            return Cue(Level.CATEGORY, entry.category)
        if target is Level.ONSET:
            return Cue(Level.ONSET, italian_onset(entry.word) + "…")
        return Cue(Level.WORD, entry.word)

    @staticmethod
    def _echo_source(recent_words: Sequence[str]) -> list:
        """Recent words without search phrases ("come si chiama" is not worth echoing)."""
        words = [normalize(w) for w in recent_words if normalize(w)]
        text = " " + " ".join(words) + " "
        for phrase in SEARCH_PHRASES:
            text = text.replace(" " + phrase + " ", " ")
        return text.split()

    def reset(self) -> None:
        """Call when the user resumes speaking."""
        self._given.clear()
