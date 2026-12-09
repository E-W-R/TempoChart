"""Helpers available to generated question code (injected into its namespace).

Both are deterministic for a given question and snapshot (they hash the question id and the
snapshot's latest period) and usually differ between snapshots, so a claim or the position of the
correct option isn't fixed by the question. The id matters: generated code uses salts like "q9",
which repeat across charts, and many tables share a latest period.
"""

from __future__ import annotations

import hashlib
import math
from functools import partial
from typing import Any, Sequence

import pandas as pd


def _h(data: pd.DataFrame, salt: str, qid: str) -> int:
    latest = pd.Timestamp(data["period_start"].max()).isoformat()
    return int(hashlib.sha256(f"{qid}|{latest}|{salt}".encode()).hexdigest(), 16)


def choose(data: pd.DataFrame, options: Sequence[Any], salt: str = "", *, qid: str = "") -> Any:
    """One of `options`, picked from the snapshot's latest period (and `salt`)."""
    options = list(options)
    if not options:
        raise ValueError("choose() needs at least one option")
    return options[_h(data, f"{salt}|{options!r}", qid) % len(options)]


def numeric_options(data: pd.DataFrame, value: float, step: float, n: int = 4, salt: str = "",
                    ndigits: int = 0, *, qid: str = "") -> tuple[list[float], int]:
    """`n` ascending options spaced by `step`, one of which is `value` (rounded to `ndigits`).

    Returns (options, index of the correct option). The correct option's position is picked from
    the snapshot, and is moved if it would put an option below zero for a non-negative value.
    """
    if not (step > 0 and math.isfinite(step) and math.isfinite(value)):
        raise ValueError("numeric_options() needs a finite value and a positive step")
    k = _h(data, f"{salt}|options", qid) % n
    if value >= 0:
        k = min(k, int(value // step))  # keep every option >= 0
    opts = [round(value + (i - k) * step, ndigits) for i in range(n)]
    return opts, k


def for_question(qid: str) -> dict[str, Any]:
    """The helpers bound to one question, for its namespace."""
    return {"choose": partial(choose, qid=qid), "numeric_options": partial(numeric_options, qid=qid)}
