"""Reference implementation of Eco Mnemonico's freeze detector and cue ladder.

This package is an executable specification: plain Python, no dependencies.
The iOS (Swift) implementation must reproduce its behaviour on the same
test scenarios. It is not tuned on real speech; all thresholds are
uncalibrated starting points (see docs/decisioni/ADR-0004).
"""

from .detector import Decision, DetectorConfig, FreezeDetector, Word
from .cues import Cue, CueLadder, VocabularyEntry
from .punctuation import punctuate_by_pauses

__all__ = [
    "Cue",
    "CueLadder",
    "Decision",
    "DetectorConfig",
    "FreezeDetector",
    "VocabularyEntry",
    "Word",
    "punctuate_by_pauses",
]
