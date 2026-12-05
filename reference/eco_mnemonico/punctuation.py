"""Pause-based punctuation.

Whisper punctuates elderly Italian speech unreliably; pause length is a more
stable signal. Rule (from the March 2026 research, uncalibrated):
gap < 0.5 s -> comma, 0.5-2 s -> full stop, > 2 s -> ellipsis.
Gaps below ``min_gap_s`` are ordinary word boundaries.
"""

from __future__ import annotations

from typing import Sequence

from .detector import Word


def punctuate_by_pauses(
    words: Sequence[Word],
    min_gap_s: float = 0.25,
    comma_max_s: float = 0.5,
    stop_max_s: float = 2.0,
) -> str:
    out = []
    for i, w in enumerate(words):
        text = w.text.strip(" .,;:!?…")
        out.append(text)
        if i + 1 == len(words):
            break
        gap = words[i + 1].start_s - w.end_s
        if gap < min_gap_s:
            out.append(" ")
        elif gap < comma_max_s:
            out.append(", ")
        elif gap <= stop_max_s:
            out.append(". ")
        else:
            out.append("… ")
    return "".join(out)
