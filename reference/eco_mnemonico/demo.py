"""Walk through one synthetic freeze, second by second.

Run from the reference/ folder:  python -m eco_mnemonico.demo
Everything here is synthetic; no real speech is involved.
"""

from .cues import CueLadder, VocabularyEntry
from .detector import FreezeDetector


def main() -> None:
    vocabulary = [
        VocabularyEntry("Mario", "il vicino", ("mercato", "vicino", "incontrato", "casa")),
        VocabularyEntry("Stefania", "tua nipote", ("nipote", "domenica", "pranzo")),
    ]
    said = "stamattina al mercato ho incontrato come si chiama il".split()

    detector = FreezeDetector()
    detector.add_words(said)
    ladder = CueLadder(vocabulary)

    print("Detto:", " ".join(said))
    print()
    onset = None
    for tenths in range(0, 75, 5):
        silence = tenths / 10
        a = detector.assess(silence, speech_prob=0.05)
        line = f"silenzio {silence:>3.1f} s  {a.decision.value:<8} {a.reason}"
        if a.decision.value == "freeze":
            onset = silence if onset is None else onset
            cue = ladder.cue(silence - onset, detector.buffer)
            if cue:
                line += f"\n                 -> indizio livello {int(cue.level)}: «{cue.text}»"
        print(line)


if __name__ == "__main__":
    main()
