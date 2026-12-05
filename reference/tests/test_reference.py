import json
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from eco_mnemonico import CueLadder, FreezeDetector, VocabularyEntry, Word, punctuate_by_pauses  # noqa: E402
from eco_mnemonico.cues import Level, italian_onset  # noqa: E402

SCENARIOS = json.loads((pathlib.Path(__file__).parent / "scenarios.json").read_text(encoding="utf-8"))["scenarios"]


class TestFreezeDetectorScenarios(unittest.TestCase):
    def test_synthetic_scenarios(self):
        for s in SCENARIOS:
            with self.subTest(s["id"]):
                d = FreezeDetector()
                d.add_words(s["words"].split())
                a = d.assess(s["silence_s"], s["speech_prob"])
                self.assertEqual(a.decision.value, s["expected"], f'{s["id"]}: {a.reason}')


class TestFreezeDetectorRules(unittest.TestCase):
    def test_buffer_keeps_last_words(self):
        d = FreezeDetector()
        d.add_words([str(i) for i in range(25)])
        self.assertEqual(len(d.buffer), d.config.buffer_words)
        self.assertEqual(d.buffer[-1], "24")

    def test_punctuation_and_case_are_ignored(self):
        d = FreezeDetector()
        d.add_words(["Siamo", "andati", "DA..."])
        self.assertTrue(d.is_freeze(1.8, None))

    def test_typographic_apostrophe(self):
        d = FreezeDetector()
        d.add_words(["siamo", "stati", "dall’"])
        self.assertTrue(d.lexically_incomplete())

    def test_never_freeze_below_natural_pause(self):
        d = FreezeDetector()
        d.add_words("come si chiama".split())
        self.assertFalse(d.is_freeze(0.79, 0.0))

    def test_lexical_only_mode_matches_neural_quiet(self):
        for words in ["e allora", "devo prendere la", "sono andata al mercato"]:
            a, b = FreezeDetector(), FreezeDetector()
            a.add_words(words.split())
            b.add_words(words.split())
            self.assertEqual(a.is_freeze(1.2, None), b.is_freeze(1.2, 0.05), words)


class TestCueLadder(unittest.TestCase):
    VOCAB = [
        VocabularyEntry("Mario", "il vicino", ("mercato", "vicino", "incontrato")),
        VocabularyEntry("Stefania", "tua nipote", ("nipote", "domenica")),
    ]
    SAID = "stamattina al mercato ho incontrato il".split()

    def test_escalation_order(self):
        ladder = CueLadder(self.VOCAB)
        got = []
        for t in [0.0, 0.5, 1.5, 2.0, 3.0, 4.5, 6.0]:
            cue = ladder.cue(t, self.SAID)
            if cue:
                got.append((cue.level, cue.text))
        self.assertEqual(
            got,
            [
                (Level.ECHO, "…mercato ho incontrato il…"),
                (Level.CATEGORY, "il vicino"),
                (Level.ONSET, "Ma…"),
                (Level.WORD, "Mario"),
            ],
        )

    def test_no_vocabulary_match_stays_at_echo(self):
        ladder = CueLadder(self.VOCAB)
        said = "ho comprato il pane e".split()
        levels = [c.level for t in [0, 2, 4, 6] if (c := ladder.cue(t, said))]
        self.assertEqual(levels, [Level.ECHO])

    def test_reset_allows_cues_again(self):
        ladder = CueLadder(self.VOCAB)
        self.assertIsNotNone(ladder.cue(0, self.SAID))
        self.assertIsNone(ladder.cue(0.5, self.SAID))
        ladder.reset()
        self.assertIsNotNone(ladder.cue(0, self.SAID))

    def test_italian_onset(self):
        self.assertEqual(italian_onset("Mario"), "Ma")
        self.assertEqual(italian_onset("Stefania"), "Ste")
        self.assertEqual(italian_onset("Anna"), "A")
        self.assertEqual(italian_onset("Gianni"), "Gia")
        self.assertEqual(italian_onset("Ciro"), "Ci")


class TestPunctuation(unittest.TestCase):
    def test_pause_based_punctuation(self):
        words = [
            Word("sono", 0.0, 0.3),
            Word("andata", 0.35, 0.8),   # 0.05 gap  -> space
            Word("al", 1.1, 1.2),        # 0.30 gap  -> comma
            Word("mercato", 1.2, 1.7),   # 0.00 gap  -> space
            Word("poi", 2.7, 2.9),       # 1.00 gap  -> stop
            Word("boh", 5.5, 5.7),       # 2.60 gap  -> ellipsis
        ]
        self.assertEqual(punctuate_by_pauses(words), "sono andata, al mercato. poi… boh")


if __name__ == "__main__":
    unittest.main()
