"""Score the cached model answers with deterministic rules (no model judge).

    python -m tempochart.eval.score                          # score every cached response, write results/scores/
    python -m tempochart.eval.score --show unresolved        # answers no rule could decide
    python -m tempochart.eval.score --show wrong --answer-type categorical --limit 40
    python -m tempochart.eval.score --rulings-sheet          # put the unresolved answers in rulings.csv to rule on
    python -m tempochart.eval.score --hand-sample 200        # blind, stratified sample to hand-grade (layer 4)
    python -m tempochart.eval.score --agreement results/scores/hand_grade.csv

Reads only local files, so re-scoring after a rule change needs no API calls:

    results/<model>/<test_set>/<qid>.json          responses (tempochart.eval.run)
    build/eval/<test_set>/answers.jsonl            gold: unrounded value, unit, scoring, span, options, labels
    build/eval/<test_set>/questions.jsonl          question text as shown (either/or options), chart and its type
    build/renders/reports/<chart_id>.json          the periods and members each chart shows
    results/scores/rulings.csv                     rulings on unresolved answers, by hand or by a judge (optional)

Writes results/scores/scores.jsonl (one row per response), results/scores/summary.md and
results/scores/intervals.csv (95% intervals for each model x test set accuracy, overall and by answer type).

Not-applicable questions are left out of every result that is not broken down by question type: the overall and
by-answer-type accuracies in summary.md and intervals.csv count only the other nine question types. summary.md's
by-question-type table shows all ten. --include-not-applicable puts them back everywhere. scores.jsonl always
has every response.

Confidence intervals: a cluster bootstrap over charts (10,000 replicates, the config seed). A chart's questions
share one image and one table, so whole charts are redrawn. --ci-cluster table (25 tables) or question gives
sensitivity checks.

Every response gets a verdict (correct, wrong or unresolved) and the rule that decided it. Unresolved answers
match no rule (an unknown label, an unparseable number); they count as wrong until rulings.csv rules on them,
and the summary reports how much of each score rests on those rulings.

Extraction: the last non-empty <answer> tag; otherwise the last non-empty line; otherwise a parse failure. A
response cut off at the token limit is a parse failure even if its last line looks like an answer. Parse
failures are scored wrong and counted separately; so are answers rescued by the last-line fallback.

Rules, by answer type:
  numeric          one number, after stripping $, %, commas, unit words and the Unicode minus; "k", "thousand",
                   "million", "billion" are converted into the question's unit. Correct within 5% of the gold
                   value (scoring="relative") or 5% of the span (scoring="span"). A range is wrong. Off by x1000
                   (x100 for percents) or with the wrong sign: wrong, flagged for the error analysis.
  multiple_choice  the letter; an option's text or value instead is mapped to its letter.
  binary           Yes = True, No = False.
  categorical      Not Applicable: any "not shown / not provided / cannot be determined" phrasing.
                   Periods: parsed as dates ("Jan 2026" = "January 2026" = "2026-01"); a year or month alone is
                   accepted only when the chart shows a single period in it.
                   Chart members: the member name or its chart label, after normalizing case, accents,
                   punctuation, "&"/"and", a leading "the", codes like "[458]" and province abbreviations.
                   Phrases from the question (either/or): the option the answer names, by the words that
                   tell the two options apart ("lowest bar" names "the lowest bar", not "the highest bar").
"""

from __future__ import annotations

import argparse
import csv
import html
import json
import math
import random
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, field
from functools import lru_cache
from pathlib import Path
from typing import Any

from tempochart.config import ROOT, load_config, path

RESULTS = ROOT / "results"
SCORES = RESULTS / "scores"
RULINGS = SCORES / "rulings.csv"
NA_GOLD = "Not Applicable"


# ----------------------------------------------------------------------------- text normalisation

DASHES = dict.fromkeys(map(ord, "\u2010\u2011\u2012\u2013\u2014\u2015\u2212\ufe63\uff0d"), "-")
QUOTES = {**dict.fromkeys(map(ord, "\u201c\u201d\u201e\u00ab\u00bb"), '"'), **dict.fromkeys(map(ord, "\u2018\u2019\u201a`\u00b4"), "'")}


def clean(s: str) -> str:
    """Surface clean-up of an answer: HTML entities, Unicode dashes/quotes, markdown, LaTeX, whitespace."""
    s = html.unescape(s)
    s = unicodedata.normalize("NFKC", s).translate(DASHES).translate(QUOTES)
    s = re.sub(r"\\boxed\{(.*)\}", r"\1", s)
    s = re.sub(r"\\(?:text|textbf|mathrm)\{([^{}]*)\}", r"\1", s)
    s = s.replace("\\%", "%").replace("\\$", "$").replace("\\,", "")
    s = s.replace("*", "").replace("`", "").replace("__", "")
    s = re.sub(r"^\s*(?:[-\u2022>]\s+)", "", s)
    s = re.sub(r"^\s*(?:the\s+)?(?:final\s+)?answer(?:\s+is)?\s*[:\-]\s*", "", s, flags=re.I)
    s = re.sub(r"\s+", " ", s).strip()
    s = s.strip("\"' ")
    return re.sub(r"[.;,:]+$", "", s).strip()


def fold(s: str) -> str:
    """Matching form of a label: lowercase, no accents, '&' = 'and', no punctuation, no leading article."""
    s = unicodedata.normalize("NFKD", clean(s))
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    s = s.replace("&", " and ")
    s = re.sub(r"[.']", "", s)  # B.C. -> bc, Man. -> man, St. John's -> st johns
    s = re.sub(r"[\W_]+", " ", s).strip()
    return re.sub(r"^(?:the|a|an) ", "", s)


PROVINCES = {
    "newfoundland and labrador": ["nl", "nfld", "nf", "nfld and lab", "nfld and labrador", "newfoundland", "nlb"],
    "prince edward island": ["pe", "pei"],
    "nova scotia": ["ns"],
    "new brunswick": ["nb"],
    "quebec": ["qc", "que", "pq"],
    "ontario": ["on", "ont"],
    "manitoba": ["mb", "man"],
    "saskatchewan": ["sk", "sask"],
    "alberta": ["ab", "alta"],
    "british columbia": ["bc"],
    "yukon": ["yt", "yk", "yukon territory"],
    "northwest territories": ["nt", "nwt"],
    "nunavut": ["nu", "nvt", "nun"],
}
ALIAS = {a: full for full, alts in PROVINCES.items() for a in alts}
PROVINCE_NAMES = {fold(p) for p in PROVINCES}


def canon(folded: str) -> str:
    return ALIAS.get(folded, folded)


def strip_code(s: str) -> str:
    """'Electronics and appliances retailers [4492]' -> 'Electronics and appliances retailers'."""
    return re.sub(r"\s*\[[^\]]*\]", "", s).strip()


def strip_paren(s: str) -> str:
    """'Vancouver (YVR)' -> 'Vancouver'."""
    return re.sub(r"\s*\([^)]*\)", "", s).strip()


def strip_province(s: str) -> str:
    """'Toronto, Ontario' -> 'Toronto' (only a trailing province or territory name)."""
    head, sep, tail = s.rpartition(",")
    return head.strip() if sep and canon(fold(tail)) in PROVINCE_NAMES else s


STOP = {"the", "a", "an", "its", "their", "it", "of", "to", "in", "on", "at", "for", "that", "this", "those", "these",
        "one", "ones", "shown", "chart", "is", "was", "are", "were", "be", "or", "and", "s", "with", "by"}
NEGATION = {"not", "no", "neither", "nor", "never", "none"}


def content_tokens(s: str) -> list[str]:
    return [t for t in fold(s).split() if t not in STOP]


# ----------------------------------------------------------------------------- extraction

TAG = re.compile(r"<answer>(.*?)</answer>", re.S | re.I)
OPEN_TAG = re.compile(r"<answer>(.*)$", re.S | re.I)


def extract(rec: dict) -> tuple[str | None, str]:
    """(answer text, how it was found): tag | tag_unclosed | last_line, or None with token_limit | empty."""
    content = rec.get("content") or ""
    if rec.get("finish_reason") == "length" or rec.get("hit_token_limit"):
        return None, "token_limit"
    tags = [t.strip() for t in TAG.findall(content) if t.strip()]
    if tags:
        return tags[-1], "tag"
    if m := OPEN_TAG.search(content):
        if m.group(1).strip():
            return m.group(1).strip(), "tag_unclosed"
    lines = [ln.strip() for ln in TAG.sub("", content).splitlines() if ln.strip()]
    if lines:
        return lines[-1], "last_line"
    return None, "empty"


# ----------------------------------------------------------------------------- not applicable

NA_RE = re.compile(r"""
    \bn/a\b | ^na$ | \bnot\s+applicable\b | \bnot\s+determinable\b | \bindeterminate\b | \bunknown\b
  | \bnot\s+(?:(?:explicitly|directly|separately|specifically|clearly|individually)\s+)?
        (?:shown|displayed|depicted|included|present(?:ed)?|listed|provided|available|given|mentioned|visible|plotted
          |labell?ed|reported|represented|indicated|identified|specified|contained|found|covered|broken\s+out
          |part\s+of|in\s+the\s+(?:chart|graph|figure|data|legend)|on\s+the\s+(?:chart|graph|figure))\b
  | \b(?:cannot|can\s*not|can't|unable\s+to|impossible\s+to|not\s+possible\s+to)\s+(?:be\s+)?
        (?:determined?|tell|answer(?:ed)?|read|know|find|found|identif(?:y|ied)|calculat(?:e|ed)|comput(?:e|ed)
          |establish(?:ed)?|derived?|say|see|give|provide|estimate[d]?)\b
  | \b(?:does|do|did|is|are)\s*(?:not|n't)\s+(?:show|display|include|contain|provide|have|list|depict|present|plot
          |give|feature|cover|report|break|appear|exist|shown|included|listed|present)\b
  | \bno\s+(?:data|information|value|values|such|separate|specific|category|series|bar|line|slice|segment|label
          |entry|mention|figure|indication|record)\b
  | \b(?:information|data|value|values)\s+(?:is\s+|are\s+)?(?:not\s+available|unavailable|missing|absent)\b
  | \binsufficient\s+(?:data|information)\b | \b(?:isn't|aren't|wasn't)\s+(?:shown|included|listed|on|in)\b
  | \bnot\s+(?:among|one\s+of)\b                                    # "not among the nine cities shown"
  | \bnot\s+an?\s+(?:[\w.'&-]+\s+){1,3}?(?:shown|displayed|plotted|included|that\s+appears?)\b  # "not a category shown"
  | \bno\s+(?:[\w.'()&-]+\s+){0,6}?(?:(?:is|are)\s+)?(?:shown|displayed|present|plotted|depicted|included|presented)\b
                                                                     # "No Fish series is displayed", "no X data shown"
""", re.I | re.X)


def says_not_applicable(s: str) -> bool:
    return bool(NA_RE.search(clean(s)))


def says_none(s: str) -> bool:
    """'None', 'Neither; they were the same', 'Both': no single answer, to a question that has one."""
    toks = fold(s).split()
    return bool(toks) and (toks[0] in ("none", "neither", "nothing") or toks == ["both"] or toks[:2] == ["no", "one"])


# ----------------------------------------------------------------------------- numbers

NUM_RE = re.compile(r"(?<![\w.])([-+]?)(\d{1,3}(?:,\d{3})+(?![\d,])|\d+)(\.\d+)?(?!\.?\d)|(?<![\w.])([-+]?)(\.\d+)")
RANGE_RE = re.compile(r"\d\s*%?\s*(?:-|to|or)\s*[-+]?\$?\s*\d|\bbetween\s+[-+]?\$?\d[\d,.]*\s*%?\s+and\s+[-+]?\$?\d")
SCALE_WORDS = [  # (pattern right after the number, factor); single letters are case-sensitive (5 m = 5 months)
    (r"(?i:thousands?)\b|[kK]\b", 1e3),
    (r"(?i:millions?|mn|mil)\b|MM\b|M\b", 1e6),
    (r"(?i:billions?|bn|bil)\b|B\b", 1e9),
    (r"(?i:trillions?|tn)\b|T\b", 1e12),
]
MONTH_NAMES = r"(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)"
DATE_SPAN_RE = re.compile(rf"\b{MONTH_NAMES}\.?[\s,\-']*(?:\d{{4}})\b|\b(?:19|20)\d{{2}}-\d{{2}}\b|\(\s*(?:19|20)\d{{2}}\s*\)", re.I)


def unit_scale(unit: str | None) -> float:
    u = (unit or "").lower()
    for word, f in (("trillion", 1e12), ("billion", 1e9), ("million", 1e6), ("thousand", 1e3)):
        if word in u:
            return f
    return 1.0


@dataclass
class Parsed:
    kind: str                      # single | range | multiple | none
    value: float | None = None
    scale: float = 1.0             # scale word found after the number (1 = none)


def parse_number(s: str) -> Parsed:
    t = clean(s).replace("\u2212", "-")
    t = DATE_SPAN_RE.sub(" ", t)  # "in Sep 2026", "(2026)": dates are not the answer
    t = re.sub(r"(?i)\b(?:approximately|approx\.?|about|around|roughly|nearly|almost|circa|ca\.|est\.?|estimated)\b|[~\u2248]", " ", t)
    nums = []
    for m in NUM_RE.finditer(t):
        if m.group(2):
            sign, whole, frac = m.group(1), m.group(2), m.group(3) or ""
        else:
            sign, whole, frac = m.group(4), "0", m.group(5)
        v = float(whole.replace(",", "") + frac) * (-1 if sign == "-" else 1)
        scale = 1.0
        after = t[m.end():].lstrip()
        for pat, f in SCALE_WORDS:
            if re.match(pat, after):
                scale = f
                break
        nums.append((v, scale, m.start()))
    if not nums:
        return Parsed("none")
    if len(nums) >= 2 and RANGE_RE.search(t):
        return Parsed("range", nums[0][0], nums[0][1])
    distinct = {(v * sc) for v, sc, _ in nums}
    if len(distinct) > 1:
        return Parsed("multiple", nums[0][0], nums[0][1])
    v, sc, _ = nums[0]
    return Parsed("single", v, sc)


def within(v: float, gold: float, tol: float) -> bool:
    return abs(v - gold) <= tol + 1e-9 * max(1.0, abs(gold))


# ----------------------------------------------------------------------------- periods

MONTHS = {"jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6, "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12}
ISO_GOLD = re.compile(r"^(\d{4})-(\d{2})-\d{2}T")
P_ISO = re.compile(r"\b((?:19|20)\d{2})[-/.](\d{1,2})(?:[-/.]\d{1,2})?\b")
P_MY = re.compile(r"\b(\d{1,2})/((?:19|20)\d{2})\b")
P_MON_Y = re.compile(rf"\b({MONTH_NAMES})\.?[\s,\-]*('?\d{{2}}|(?:19|20)\d{{2}})\b", re.I)
P_Y_MON = re.compile(rf"\b((?:19|20)\d{{2}})[\s,\-]+({MONTH_NAMES})\b\.?", re.I)
P_MON = re.compile(rf"\b({MONTH_NAMES})\b\.?", re.I)
P_YEAR = re.compile(r"\b((?:19|20)\d{2})\b")


def _month(name: str) -> int:
    return MONTHS[name.lower()[:3]]


def _year(y: str) -> int:
    y = y.lstrip("'")
    return int(y) if len(y) == 4 else 2000 + int(y)


def parse_periods(s: str) -> list[tuple[int | None, int | None]]:
    """Every period the answer names, as (year, month); a part it leaves out is None."""
    t = clean(s)
    found: list[tuple[int | None, int | None]] = []

    def take(rx: re.Pattern, conv) -> None:
        nonlocal t
        for m in list(rx.finditer(t)):
            ym = conv(m)
            if ym is not None:
                found.append(ym)
        t = rx.sub(" ", t)

    take(P_ISO, lambda m: (int(m.group(1)), int(m.group(2))) if 1 <= int(m.group(2)) <= 12 else None)
    take(P_MY, lambda m: (int(m.group(2)), int(m.group(1))) if 1 <= int(m.group(1)) <= 12 else None)
    take(P_MON_Y, lambda m: (_year(m.group(2)), _month(m.group(1))))
    take(P_Y_MON, lambda m: (int(m.group(1)), _month(m.group(2))))
    short = len(t.split()) <= 4  # a bare month or year counts only in a short answer ("may", "2026 values")
    if short:
        take(P_MON, lambda m: (None, _month(m.group(1))))
        take(P_YEAR, lambda m: (int(m.group(1)), None))
    return list(dict.fromkeys(found))


def month_index(p: str) -> int | None:
    m = re.match(r"^(\d{4})-(\d{2})", p or "")
    return int(m.group(1)) * 12 + int(m.group(2)) - 1 if m else None


def periods_shown(summary: dict) -> tuple[set[tuple[int, int]] | None, bool]:
    """(periods the chart shows as (year, month), approximate?) from its render summary. When the summary is
    not an even grid (tables that skip months), every month from the first to the latest: a superset."""
    a, b = month_index(summary.get("first_period")), month_index(summary.get("latest_period"))
    n, step = summary.get("n_periods"), summary.get("period_step")
    if a is None or b is None:
        return None, True
    if n and step and a + step * (n - 1) == b:
        idx, approx = range(a, b + 1, step), False
    elif a == b:
        idx, approx = [a], False
    else:
        idx, approx = range(a, b + 1), True
    return {(i // 12, i % 12 + 1) for i in idx}, approx


# ----------------------------------------------------------------------------- either/or options

ANSWER_PAIR = re.compile(r'answer(?:\s+with)?(?:\s+either)?\s*:?\s*"([^"]+)"\s*,?\s*or\s+(?:with\s+)?"([^"]+)"', re.I)
QUOTED_PAIR = re.compile(r'"([^"]+)"\s*,?\s*or\s+(?:[a-z]+\s+){0,3}?"([^"]+)"')
OR_PREP = r"(?:(?:to\s+that\s+of|to|for|in|of|than|that\s+of|the\s+one\s+for|with|on|at|by)\s+)?"
OR_AFTER = re.compile(r"^\s*,?\s+or\s+" + OR_PREP)
OR_BEFORE = re.compile(r"\s*,?\s+or\s+" + OR_PREP + "$")
RIGHT_STOP = re.compile(r"[?,;:!]|\.(?:\s*$)|\s(?:than|compared|relative|when|over|during|from|across|between|among|as)\s")
LEFT_STOP = {"to", "for", "than", "of", "is", "are", "was", "were", "be", "been", "between", "closer", "from", "in", "on",
             "at", "by", "with", "that", "which", "whether", "as", "or", "either"}


def soft(s: str) -> str:
    return unicodedata.normalize("NFKC", s).translate(DASHES).translate(QUOTES).lower()


def question_options(text: str, surfaces: list[str]) -> tuple[str, str] | None:
    """(gold option, other option) of an either/or question, from `Answer "X" or "Y"`, a quoted "X" or "Y",
    or the words next to " or " beside the gold answer in the text. None if they can't be found."""
    t = soft(text)
    golds = [soft(g).strip() for g in surfaces if g and g.strip()]
    gfold = {fold(g) for g in golds}

    def order(a: str, b: str) -> tuple[str, str] | None:
        if fold(a) in gfold:
            return a.strip(), b.strip()
        if fold(b) in gfold:
            return b.strip(), a.strip()
        return None

    for rx in (ANSWER_PAIR, QUOTED_PAIR):
        for m in rx.finditer(t):
            if o := order(m.group(1), m.group(2)):
                return o
    for g in golds:
        words = g.split()
        n = len(words)
        stops = LEFT_STOP - set(words)  # "the left edge of its box": "of" is part of the option
        for m in re.finditer(re.escape(g), t):
            i, j = m.start(), m.end()
            if (k := OR_AFTER.match(t[j:])):
                rest = t[j + k.end():]
                # "than" is part of the option when the gold has it too ("more than half or less than half")
                # or when the gold has the word after it ("at least half of them or fewer than half of them")
                stop = next((x for x in RIGHT_STOP.finditer(rest) if x.group().strip() not in words
                             and not set(content_tokens(" ".join(rest[x.end():].split()[:1]))) & set(content_tokens(g))), None)
                other = " ".join((rest[:stop.start()] if stop else rest).split()[: n + 1]).strip("\"' ")
                if other:
                    return g, other
            if (k := OR_BEFORE.search(t[:i])):
                take = []
                for w in reversed(t[:k.start()].split()):
                    if re.search(r"[?,;:!]$", w) or w in stops:
                        break
                    take.append(w)
                    if len(take) >= n:
                        break
                other = " ".join(reversed(take)).strip("\"' ")
                if other:
                    return g, other
    return None


# ----------------------------------------------------------------------------- per-question context


@dataclass
class Context:
    """Everything the rules need about one question at one test set."""
    gold: dict                    # the answers.jsonl row
    question: dict                # the questions.jsonl row
    members: set[str] = field(default_factory=set)            # dimension members the chart's data has
    periods: set[tuple[int, int]] | None = None               # periods the chart shows
    periods_approx: bool = False


@dataclass
class Verdict:
    verdict: str                  # correct | wrong | unresolved
    rule: str
    parsed: Any = None            # what the rule compared (number, letter, period, label)
    flags: list[str] = field(default_factory=list)
    detail: str = ""


def label_index(ctx: Context) -> dict[str, set[str]]:
    """Matching key -> members it names: each member's name, chart label and their trimmed forms."""
    labels = ctx.gold.get("labels") or {}
    idx: dict[str, set[str]] = defaultdict(set)
    for mem in set(ctx.members) | set(labels):
        lab = labels.get(mem, mem)
        for form in {mem, lab, strip_code(mem), strip_paren(mem), strip_paren(lab), strip_province(strip_code(mem))}:
            if form and (k := canon(fold(form))):
                idx[k].add(mem)
    return idx


def gold_member(ctx: Context) -> str | None:
    g = ctx.gold["gold"]
    labels = ctx.gold.get("labels") or {}
    if g in ctx.members or g in labels:
        return g
    by_label = [m for m, lab in labels.items() if lab == g]
    return by_label[0] if len(by_label) == 1 else None


def members_named(ans: str, idx: dict[str, set[str]]) -> tuple[set[str], str]:
    """Members the answer names: exactly (whole answer), else by containment of a long-enough key."""
    exact = set()
    for form in {ans, strip_paren(ans)}:
        exact |= idx.get(canon(fold(form)), set())
    if exact:
        return exact, "exact"
    toks = fold(ans).split()
    padded = f" {' '.join(toks)} "
    hit = set()
    for k, mems in idx.items():
        if len(k) >= 4 and f" {k} " in padded:
            hit |= mems
    return hit, "contains"


def is_number_only(ans: str) -> bool:
    return bool(re.fullmatch(r"[-+$\s\d.,%]+", clean(ans))) and any(c.isdigit() for c in ans)


# ----------------------------------------------------------------------------- rules


def score_numeric(ans: str, ctx: Context) -> Verdict:
    g = ctx.gold
    gold = float(g["gold"])
    rel = float(load_config().get("numeric_rel_tol", 0.05))
    tol = rel * float(g["span"]) if g.get("scoring") == "span" and g.get("span") else rel * abs(gold)
    p = parse_number(ans)
    if p.kind == "single":
        v, flags = p.value, []
        if p.scale != 1.0:
            v = p.value * p.scale / unit_scale(g.get("unit"))
            flags.append("scale_word")
        if within(v, gold, tol):
            return Verdict("correct", "numeric_within_tol", v, flags, f"|{v:g} - {gold:g}| <= {tol:g}")
        # error-analysis flags; always judged by relative closeness (5% of a wide span would make 20 x 0.001 "close" to 2.9)
        for f in (1e3, 1e-3, 1e6, 1e-6) + ((100.0, 0.01) if "percent" in (g.get("unit") or "") else ()):
            if gold and within(v * f, gold, rel * abs(gold)):
                flags.append(f"scale_error_x{f:g}")
                break
        if gold and v and within(-v, gold, rel * abs(gold)):
            flags.append("sign_error")
        return Verdict("wrong", "numeric_outside_tol", v, flags, f"|{v:g} - {gold:g}| > {tol:g}")
    if p.kind == "range":
        return Verdict("wrong", "numeric_range", None, ["range"])
    if says_not_applicable(ans):
        return Verdict("wrong", "said_not_applicable")
    if p.kind == "multiple":
        return Verdict("unresolved", "numeric_multiple_numbers")
    return Verdict("unresolved", "numeric_unparsed")


def score_binary(ans: str, ctx: Context) -> Verdict:
    pos, neg = {"yes", "true"}, {"no", "false"}
    gold = ctx.gold["gold"].lower() in pos
    toks = fold(ans).split()
    first = toks[0] if toks else ""
    if first in pos | neg:
        said = first in pos
        rule = "binary_first_word"
    else:
        hits = {t in pos for t in toks if t in pos | neg}
        if len(hits) != 1:
            return Verdict("wrong", "said_not_applicable") if says_not_applicable(ans) else Verdict("unresolved", "binary_unparsed")
        said = hits.pop()
        rule = "binary_word"
    return Verdict("correct" if said == gold else "wrong", rule, "Yes/True" if said else "No/False")


def _option_by_text(ans: str, options: dict[str, str]) -> list[str]:
    fa = fold(ans)
    hits = [k for k, v in options.items() if fold(v) == fa]
    if hits:
        return hits
    pa = parse_number(ans)
    if pa.kind != "single":
        return []
    out = []
    for k, v in options.items():
        pv = parse_number(v)
        if pv.kind == "single" and math.isclose(pa.value * pa.scale, pv.value * pv.scale, rel_tol=1e-9, abs_tol=1e-12):
            out.append(k)
    return out


def score_multiple_choice(ans: str, ctx: Context) -> Verdict:
    options = ctx.gold.get("options") or {}
    gold = ctx.gold["gold"]
    a = clean(ans)
    m = re.match(r"^(?:(?:option|choice|answer)\s+)?\(?([A-Ea-e])\)?(?=$|[\s).:,\]\-])\)?[.:]?\s*(.*)$", a, re.I)
    if m and (m.group(1).isupper() or not m.group(2)):
        letter, rest = m.group(1).upper(), m.group(2).strip()
        if letter not in options:
            return Verdict("wrong", "mc_letter_not_an_option", letter)
        flags = []
        if rest and (by_text := _option_by_text(rest, options)) and letter not in by_text:
            flags.append(f"mc_text_names_{''.join(by_text)}")
        return Verdict("correct" if letter == gold else "wrong", "mc_letter", letter, flags)
    hits = _option_by_text(a, options)
    if len(hits) == 1:
        return Verdict("correct" if hits[0] == gold else "wrong", "mc_option_text", hits[0], ["mc_text_not_letter"])
    if says_not_applicable(ans):
        return Verdict("wrong", "said_not_applicable")
    return Verdict("unresolved", "mc_unparsed" if not hits else "mc_several_options", "".join(hits))


def score_period(ans: str, ctx: Context) -> Verdict:
    m = ISO_GOLD.match(ctx.gold["gold"])
    gy, gm = int(m.group(1)), int(m.group(2))
    found = parse_periods(ans)
    flags = ["periods_approx"] if ctx.periods_approx else []
    if not found:
        if says_not_applicable(ans):
            return Verdict("wrong", "said_not_applicable")
        return Verdict("unresolved", "period_unparsed")
    if len(found) > 1:
        if any(p in ((gy, gm), (gy, None), (None, gm)) for p in found):
            return Verdict("unresolved", "period_several_incl_gold", found, flags + ["several_answers"])
        return Verdict("wrong", "period_several", found, flags + ["several_answers"])
    y, mo = found[0]
    shown = ctx.periods
    if y is not None and mo is not None:
        return Verdict("correct" if (y, mo) == (gy, gm) else "wrong", "period_exact" if (y, mo) == (gy, gm) else "period_other", f"{y}-{mo:02d}", flags)
    if y is not None:
        if y != gy:
            return Verdict("wrong", "period_other", str(y), flags)
        unique = shown is not None and sum(p[0] == y for p in shown) == 1
        return Verdict("correct" if unique else "wrong", "period_year_unique" if unique else "period_year_ambiguous", str(y), flags)
    if mo != gm:
        return Verdict("wrong", "period_other", f"month {mo}", flags)
    unique = shown is not None and sum(p[1] == mo for p in shown) == 1
    return Verdict("correct" if unique else "wrong", "period_month_unique" if unique else "period_month_ambiguous", f"month {mo}", flags)


def score_phrase(ans: str, ctx: Context, surfaces: list[str]) -> Verdict | None:
    """An answer that is a phrase from the question (either/or options). None if no rule decides."""
    fa = " ".join(content_tokens(ans))
    if fa and fa in {" ".join(content_tokens(s)) for s in surfaces}:
        return Verdict("correct", "phrase_exact", clean(ans))
    opts = question_options(ctx.question["text"], surfaces)
    if not opts:
        return None
    g_opt, o_opt = opts
    if fa and fa == " ".join(content_tokens(o_opt)):
        return Verdict("wrong", "phrase_other_option", clean(ans), detail=f"options: {g_opt!r} / {o_opt!r}")
    a = set(content_tokens(ans))
    if a & NEGATION:
        return None
    dg = set(content_tokens(g_opt)) - set(content_tokens(o_opt))
    do = set(content_tokens(o_opt)) - set(content_tokens(g_opt))
    # words tell the options apart; numbers only when nothing else does ("above" / "below 68%", but "25-29" / "15-19")
    dg = {w for w in dg if not w.isdigit()} or dg
    do = {w for w in do if not w.isdigit()} or do
    hg, ho = a & dg, a & do
    if hg and not ho:
        return Verdict("correct", "phrase_distinct_words", clean(ans), detail=f"names {sorted(hg)}; options: {g_opt!r} / {o_opt!r}")
    if ho and not hg:
        return Verdict("wrong", "phrase_other_distinct_words", clean(ans), detail=f"names {sorted(ho)}; options: {g_opt!r} / {o_opt!r}")
    return None


def score_categorical(ans: str, ctx: Context) -> Verdict:
    g = ctx.gold
    gold = g["gold"]
    idx = label_index(ctx)
    if gold == NA_GOLD:
        if says_not_applicable(ans):
            flags = ["na_with_value"] if parse_number(ans).kind != "none" else []
            return Verdict("correct", "na_phrase", flags=flags)
        if parse_number(ans).kind != "none":
            return Verdict("wrong", "na_gave_value", clean(ans))
        named, how = members_named(ans, idx)
        if named and how == "exact":
            return Verdict("wrong", "na_gave_label", sorted(named)[0])
        if parse_periods(ans):
            return Verdict("wrong", "na_gave_period", clean(ans))
        if opts := question_options(ctx.question["text"], [ans]):
            return Verdict("wrong", "na_gave_option", clean(ans), detail=f"options: {opts}")
        return Verdict("unresolved", "na_unclear")
    named, how = members_named(ans, idx)
    if says_not_applicable(ans) and not (named and how == "exact"):  # a label like "Unknown" is still a label
        return Verdict("wrong", "said_not_applicable")
    if says_none(ans) and not named:
        return Verdict("wrong", "said_none_or_neither", clean(ans))
    if ISO_GOLD.match(str(gold)):
        return score_period(ans, ctx)
    gm = gold_member(ctx)
    if gm is not None:
        if named == {gm} or (how == "exact" and gm in named):
            return Verdict("correct", f"member_{how}", gm)
        if named and gm not in named:
            return Verdict("wrong", f"member_other_{how}", sorted(named)[0])
        surfaces = [gm, (g.get("labels") or {}).get(gm, gm), g.get("display") or ""]
        if v := score_phrase(ans, ctx, surfaces):
            return v
        if parse_periods(ans) and not named:
            return Verdict("wrong", "member_gave_period", clean(ans))
        return Verdict("unresolved", "member_unmatched" if not named else "member_several", sorted(named) or None)
    if v := score_phrase(ans, ctx, [gold, g.get("display") or ""]):
        return v
    if named and how == "exact":
        return Verdict("wrong", "phrase_gave_label", sorted(named)[0])
    return Verdict("unresolved", "phrase_unmatched")


RULES = {
    "numeric": score_numeric,
    "binary": score_binary,
    "multiple_choice": score_multiple_choice,
    "categorical": score_categorical,
}


def score_answer(ans: str, ctx: Context) -> Verdict:
    return RULES[ctx.gold["answer_type"]](ans, ctx)


# ----------------------------------------------------------------------------- loading


def model_keys() -> list[str]:
    return list(load_config()["eval_models"])


def test_set_names() -> list[str]:
    return list(load_config()["test_sets"])


def eval_dir() -> Path:
    return path("qa_build").parent / "eval"


def read_jsonl(p: Path) -> list[dict]:
    return [json.loads(line) for line in p.read_text().splitlines() if line.strip()]


@lru_cache(maxsize=None)
def render_summary(chart_id: str, ts: str) -> dict:
    rp = path("renders") / "reports" / f"{chart_id}.json"
    if not rp.exists():
        return {}
    return ((json.loads(rp.read_text()).get("test_sets") or {}).get(ts) or {}).get("summary") or {}


def contexts(ts: str) -> dict[str, Context]:
    golds = {r["qid"]: r for r in read_jsonl(eval_dir() / ts / "answers.jsonl")}
    out = {}
    for q in read_jsonl(eval_dir() / ts / "questions.jsonl"):
        s = render_summary(q["chart_id"], ts)
        members = {str(v) for ser in s.get("series") or [] for v in ser.values()}
        members |= {str(v) for v in (s.get("fixed_dimensions") or {}).values()}
        periods, approx = periods_shown(s) if s else (None, True)
        out[q["qid"]] = Context(golds[q["qid"]], q, members, periods, approx)
    return out


def load_rulings() -> dict[tuple[str, str], dict]:
    """(key, answer) -> ruling, from results/scores/rulings.csv (columns key, answer, verdict, by, note)."""
    if not RULINGS.exists():
        return {}
    out = {}
    with RULINGS.open(newline="") as f:
        for r in csv.DictReader(f):
            v = (r.get("verdict") or "").strip().lower()
            if v in ("correct", "wrong"):
                out[(r["key"], r["answer"])] = {**r, "verdict": v}
    return out


RULING_FIELDS = ["key", "gold", "answer", "rule", "verdict", "by", "note"]


def update_rulings_sheet(rows: list[dict]) -> int:
    """Add every unresolved answer to rulings.csv with a blank verdict, keeping the rows already there.
    Fill verdict with correct / wrong (and by = hand or the judge's model) and re-score."""
    existing = []
    if RULINGS.exists():
        with RULINGS.open(newline="") as f:
            existing = list(csv.DictReader(f))
    have = {(r["key"], r["answer"]) for r in existing}
    new = [{"key": r["key"], "gold": r["display"], "answer": r["answer"] or "", "rule": r["rule"], "verdict": "", "by": "", "note": ""}
           for r in rows if r["verdict"] == "unresolved" and (r["key"], r["answer"] or "") not in have]
    RULINGS.parent.mkdir(parents=True, exist_ok=True)
    tmp = RULINGS.with_suffix(".csv.tmp")
    with tmp.open("w", newline="") as f:
        w = csv.DictWriter(f, RULING_FIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows(existing + new)
    tmp.replace(RULINGS)
    return len(new)


def score_all(models: list[str] | None = None, sets: list[str] | None = None) -> list[dict]:
    rulings = load_rulings()
    rows = []
    for ts in sets or test_set_names():
        if not (eval_dir() / ts / "answers.jsonl").exists():
            continue
        ctxs = contexts(ts)
        for model in models or model_keys():
            d = RESULTS / model / ts
            for p in sorted(d.glob("*.json")) if d.is_dir() else []:
                rec = json.loads(p.read_text())
                ctx = ctxs.get(rec["qid"])
                if ctx is None:
                    continue  # a question no longer in the evaluation set
                rows.append(score_record(model, ts, rec, ctx, rulings))
    return rows


def score_record(model: str, ts: str, rec: dict, ctx: Context, rulings: dict | None = None) -> dict:
    ans, how = extract(rec)
    if ans is None:
        v = Verdict("wrong", f"parse_failure_{how}")
    else:
        try:
            v = score_answer(ans, ctx)
        except Exception as e:  # noqa: BLE001 - a rule bug must not stop scoring; it shows up as unresolved
            v = Verdict("unresolved", "scorer_error", detail=f"{type(e).__name__}: {e}")
    key = f"{model}/{ts}/{rec['qid']}"
    ruled_by = None
    if v.verdict == "unresolved" and rulings and (r := rulings.get((key, ans or ""))):
        v = Verdict(r["verdict"], "ruling", v.parsed, v.flags + [f"was_{v.rule}"], r.get("note") or "")
        ruled_by = r.get("by") or "hand"
    q, g = ctx.question, ctx.gold
    return {
        "key": key, "model": model, "test_set": ts, "qid": rec["qid"], "chart_id": q["chart_id"],
        "table_id": q.get("table_id"), "chart_type": q.get("chart_type"), "library": q.get("library"),
        "time_mode": q.get("time_mode"), "question_type": g["question_type"], "answer_type": g["answer_type"],
        "gold": g["gold"], "display": g.get("display"), "unit": g.get("unit"), "scoring": g.get("scoring"),
        "span": g.get("span"), "extraction": how, "answer": ans, "parsed": v.parsed,
        "verdict": v.verdict, "correct": v.verdict == "correct", "rule": v.rule, "flags": v.flags,
        "detail": v.detail, "ruled_by": ruled_by, "parse_failure": ans is None,
        "finish_reason": rec.get("finish_reason"), "completion_tokens": rec.get("completion_tokens"),
        "cost": rec.get("cost"),
    }


# ----------------------------------------------------------------------------- reporting


def _pct(a: int, b: int) -> str:
    return f"{100 * a / b:5.1f}%" if b else "    —"


# Question types left out of every result that is not broken down by question type. A not-applicable question
# asks about something the chart does not show; how a model handles it is reported on its own.
HEADLINE_EXCLUDED = ("not_applicable",)


def headline(rows: list[dict], exclude: tuple[str, ...] = HEADLINE_EXCLUDED) -> list[dict]:
    """The rows behind every result not broken down by question type."""
    return [r for r in rows if r["question_type"] not in exclude]


def summary_md(rows: list[dict], intervals: list[dict] | None = None,
               exclude: tuple[str, ...] = HEADLINE_EXCLUDED) -> str:
    """Intervals must come from headline(rows, exclude), as main() computes them."""
    n_q = {ts: len(headline(read_jsonl(eval_dir() / ts / "questions.jsonl"), exclude)) for ts in test_set_names()
           if (eval_dir() / ts / "questions.jsonl").exists()}
    by, by_all = defaultdict(list), defaultdict(list)
    for r in rows:
        by_all[(r["model"], r["test_set"])].append(r)
        if r["question_type"] not in exclude:
            by[(r["model"], r["test_set"])].append(r)
    iv = {(i["model"], i["test_set"], i["answer_type"]): i for i in intervals or []}
    out = ["# TempoChart scores (deterministic scorer)", "",
           "Accuracy is over answered questions; unresolved answers count as wrong. "
           "`ruled` = decided by rulings.csv (hand or judge); `last line` = no <answer> tag, last line used."]
    if exclude:
        out += ["", f"Overall and by-answer-type results leave out {', '.join(f'`{q}`' for q in exclude)} questions; "
                "the by-question-type table includes them."]
    if intervals:
        i0 = intervals[0]
        out += ["", f"Brackets: {100 * i0['level']:.0f}% percentile intervals from a {i0['cluster']}-level bootstrap "
                f"({i0['replicates']} replicates; whole {i0['cluster']}s are redrawn, with all their questions)."]
    out += ["", "| model | test set | answered | accuracy | 95% CI | correct | parse fail | last line | unresolved | ruled | scale err |",
            "|---|---|---|---|---|---|---|---|---|---|---|"]
    for (m, ts), rs in sorted(by.items(), key=lambda kv: (kv[0][0], test_set_names().index(kv[0][1]))):
        c = sum(r["correct"] for r in rs)
        out.append(f"| {m} | {ts} | {len(rs)}/{n_q.get(ts, '?')} | {_pct(c, len(rs))} | {_ci(iv.get((m, ts, 'all')))} | {c} | "
                   f"{sum(r['parse_failure'] for r in rs)} | {sum(r['extraction'] == 'last_line' for r in rs)} | "
                   f"{sum(r['verdict'] == 'unresolved' for r in rs)} | {sum(r['rule'] == 'ruling' for r in rs)} | "
                   f"{sum(any(f.startswith('scale_error') for f in r['flags']) for r in rs)} |")
    out += ["", "## Accuracy by answer type", "", "| model | test set | " + " | ".join(RULES) + " |", "|---|---|" + "---|" * len(RULES)]
    for (m, ts), rs in sorted(by.items(), key=lambda kv: (kv[0][0], test_set_names().index(kv[0][1]))):
        cells = []
        for at in RULES:
            sub = [r for r in rs if r["answer_type"] == at]
            ci = f" {_ci(iv[k])}" if (k := (m, ts, at)) in iv else ""
            cells.append(f"{_pct(sum(r['correct'] for r in sub), len(sub)).strip()}{ci} ({len(sub)})")
        out.append(f"| {m} | {ts} | " + " | ".join(cells) + " |")
    qts = sorted({r["question_type"] for r in rows})
    out += ["", "## Accuracy by question type (all question types)", "",
            "| model | test set | " + " | ".join(qts) + " |", "|---|---|" + "---|" * len(qts)]
    for (m, ts), rs in sorted(by_all.items(), key=lambda kv: (kv[0][0], test_set_names().index(kv[0][1]))):
        cells = []
        for q in qts:
            sub = [r for r in rs if r["question_type"] == q]
            cells.append(f"{_pct(sum(r['correct'] for r in sub), len(sub)).strip()} ({len(sub)})")
        out.append(f"| {m} | {ts} | " + " | ".join(cells) + " |")
    out += ["", "## Rules that decided the verdicts (all question types)", "", "| rule | correct | wrong | unresolved |",
            "|---|---|---|---|"]
    rc = Counter((r["rule"], r["verdict"]) for r in rows)
    for rule in sorted({r for r, _ in rc}, key=lambda x: -sum(v for (r2, _), v in rc.items() if r2 == x)):
        out.append(f"| {rule} | {rc[(rule, 'correct')]} | {rc[(rule, 'wrong')]} | {rc[(rule, 'unresolved')]} |")
    return "\n".join(out) + "\n"


def write_outputs(rows: list[dict], intervals: list[dict] | None = None,
                  exclude: tuple[str, ...] = HEADLINE_EXCLUDED) -> None:
    SCORES.mkdir(parents=True, exist_ok=True)
    tmp = SCORES / "scores.jsonl.tmp"
    tmp.write_text("".join(json.dumps(r, ensure_ascii=False, default=str) + "\n" for r in rows))
    tmp.replace(SCORES / "scores.jsonl")
    (SCORES / "summary.md").write_text(summary_md(rows, intervals, exclude))
    if intervals:
        with (SCORES / "intervals.csv").open("w", newline="") as f:
            w = csv.DictWriter(f, INTERVAL_FIELDS)
            w.writeheader()
            w.writerows(intervals)


# ----------------------------------------------------------------------------- confidence intervals

CLUSTERS = {"chart": "chart_id", "table": "table_id", "question": "qid"}
INTERVAL_FIELDS = ["model", "test_set", "answer_type", "n", "n_clusters", "estimate", "lo", "hi",
                   "level", "cluster", "replicates"]


def bootstrap_intervals(rows: list[dict], replicates: int = 10_000, seed: int = 0, cluster: str = "chart",
                        level: float = 0.95) -> list[dict]:
    """Percentile intervals from a cluster bootstrap: each replicate redraws the clusters (charts by default)
    with replacement and keeps all of a drawn chart's questions. A chart's questions share its image and data,
    so they are not independent; redrawing single questions would make the intervals too narrow.

    One interval per model x test set, overall and by answer type, over the questions answered so far.
    """
    import numpy as np  # only the intervals need it; scoring stays stdlib

    col = CLUSTERS[cluster]
    units = sorted({r[col] for r in rows})
    ui = {u: i for i, u in enumerate(units)}
    groups: dict[tuple[str, str, str], list[dict]] = defaultdict(list)
    for r in rows:
        groups[(r["model"], r["test_set"], "all")].append(r)
        groups[(r["model"], r["test_set"], r["answer_type"])].append(r)
    if not groups:
        return []
    meta, ks, ns = [], [], []
    for (m, ts, at), rs in groups.items():
        k, n = np.zeros(len(units)), np.zeros(len(units))
        for r in rs:
            k[ui[r[col]]] += r["correct"]
            n[ui[r[col]]] += 1
        meta.append({"model": m, "test_set": ts, "answer_type": at, "n": len(rs), "n_clusters": int((n > 0).sum()),
                     "estimate": k.sum() / n.sum()})
        ks.append(k)
        ns.append(n)
    K, N = np.stack(ks, axis=1), np.stack(ns, axis=1)  # clusters x statistics
    rng = np.random.default_rng(seed)
    c = len(units)
    draws = []
    for start in range(0, replicates, 1000):  # chunks keep memory small even with --ci-cluster question
        w = rng.multinomial(c, np.full(c, 1 / c), size=min(1000, replicates - start)).astype(float)
        with np.errstate(invalid="ignore", divide="ignore"):
            draws.append((w @ K) / (w @ N))  # NaN when a replicate draws none of a statistic's clusters
    est = np.concatenate(draws)
    alpha = (1 - level) / 2
    lo, hi = np.nanquantile(est, [alpha, 1 - alpha], axis=0)
    return [{**m, "estimate": float(m["estimate"]), "lo": float(l), "hi": float(h), "level": level, "cluster": cluster,
             "replicates": replicates} for m, l, h in zip(meta, lo, hi)]


def _ci(iv: dict | None) -> str:
    return f"[{100 * iv['lo']:.1f}, {100 * iv['hi']:.1f}]" if iv else "—"


def show(rows: list[dict], which: str, answer_type: str | None, rule: str | None, limit: int) -> None:
    sel = [r for r in rows if (which == "all" or r["verdict"] == which)
           and (not answer_type or r["answer_type"] == answer_type) and (not rule or r["rule"] == rule)]
    print(f"{len(sel)} answers ({which})")
    for r in sel[:limit]:
        print(f"- {r['key']} [{r['answer_type']}/{r['question_type']}] {r['verdict']} by {r['rule']}"
              + (f" {r['flags']}" if r["flags"] else ""))
        print(f"    gold {r['display']!r}  answer {r['answer']!r}" + (f"  ({r['detail']})" if r["detail"] else ""))


# ----------------------------------------------------------------------------- hand grading (layer 4)

HAND_FIELDS = ["key", "model", "test_set", "qid", "chart_type", "answer_type", "question_type", "question", "unit",
               "scoring", "span", "gold", "answer", "extraction", "image", "hand_verdict", "hand_note"]


def hand_sample(rows: list[dict], n: int, seed: int, out: Path) -> Path:
    """A blind sample (no scorer verdicts) spread evenly over model x answer type, and over chart types within
    each cell. Fill hand_verdict with correct / wrong, then run --agreement."""
    rng = random.Random(seed)
    qtext = {(ts, q["qid"]): q for ts in test_set_names() if (eval_dir() / ts / "questions.jsonl").exists()
             for q in read_jsonl(eval_dir() / ts / "questions.jsonl")}
    cells = defaultdict(list)
    for r in rows:
        cells[(r["model"], r["answer_type"])].append(r)
    per = math.ceil(n / max(1, len(cells)))
    picked = []
    for _, rs in sorted(cells.items()):
        by_type = defaultdict(list)
        for r in rs:
            by_type[r["chart_type"]].append(r)
        for v in by_type.values():
            rng.shuffle(v)
        types = sorted(by_type)
        rng.shuffle(types)
        take = []
        while len(take) < per and any(by_type.values()):
            for t in types:
                if by_type[t] and len(take) < per:
                    take.append(by_type[t].pop())
        picked += take
    rng.shuffle(picked)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="") as f:
        w = csv.DictWriter(f, HAND_FIELDS)
        w.writeheader()
        for r in picked[:n]:
            q = qtext[(r["test_set"], r["qid"])]
            w.writerow({**{k: r.get(k) for k in HAND_FIELDS}, "question": q["text"], "gold": r["display"],
                        "image": q["image"], "hand_verdict": "", "hand_note": ""})
    return out


def agreement(rows: list[dict], csv_path: Path) -> int:
    by_key = {r["key"]: r for r in rows}
    with csv_path.open(newline="") as f:
        graded = [r for r in csv.DictReader(f) if (r.get("hand_verdict") or "").strip().lower() in ("correct", "wrong")]
    if not graded:
        print(f"no hand verdicts (correct / wrong) in {csv_path}")
        return 1
    agree, dis, per = 0, [], defaultdict(lambda: [0, 0])
    for h in graded:
        r = by_key.get(h["key"])
        if r is None:
            continue
        ok = (h["hand_verdict"].strip().lower() == "correct") == r["correct"]
        agree += ok
        per[r["answer_type"]][0] += ok
        per[r["answer_type"]][1] += 1
        if not ok:
            dis.append((h, r))
    n = sum(v[1] for v in per.values())
    print(f"scorer agrees with the hand grade on {agree}/{n} ({_pct(agree, n).strip()})")
    for at, (a, b) in sorted(per.items()):
        print(f"  {at:16s} {a}/{b}")
    for h, r in dis:
        print(f"- {r['key']}: hand {h['hand_verdict']}, scorer {r['verdict']} by {r['rule']}; gold {r['display']!r} answer {r['answer']!r}"
              + (f"  note: {h['hand_note']}" if h.get("hand_note") else ""))
    return 0


# ----------------------------------------------------------------------------- main


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--models", nargs="*", help="model keys (default: every eval_models entry)")
    ap.add_argument("--test-sets", nargs="*", help="default: every test set")
    ap.add_argument("--show", choices=["unresolved", "wrong", "correct", "all"], help="list scored answers instead of the summary")
    ap.add_argument("--answer-type", choices=list(RULES))
    ap.add_argument("--rule", help="only answers decided by this rule (with --show)")
    ap.add_argument("--limit", type=int, default=100)
    ap.add_argument("--hand-sample", type=int, metavar="N", help="write a blind sample of N answers to hand-grade")
    ap.add_argument("--hand-out", type=Path, default=SCORES / "hand_grade.csv")
    ap.add_argument("--agreement", type=Path, metavar="CSV", help="compare a hand-graded sample with the scorer")
    ap.add_argument("--rulings-sheet", action="store_true", help="add the unresolved answers to results/scores/rulings.csv")
    ap.add_argument("--no-write", action="store_true", help="don't write results/scores/")
    ap.add_argument("--include-not-applicable", action="store_true",
                    help="count not_applicable questions in the overall and by-answer-type results too")
    ap.add_argument("--ci-replicates", type=int, default=10_000, help="bootstrap replicates for the 95%% intervals (0: none)")
    ap.add_argument("--ci-cluster", choices=list(CLUSTERS), default="chart",
                    help="unit the bootstrap redraws (default chart; table is coarser, question assumes independence)")
    args = ap.parse_args(argv)
    rows = score_all(args.models, args.test_sets)
    if not rows:
        print("no cached responses found under results/", file=sys.stderr)
        return 1
    if args.show:
        show(rows, args.show, args.answer_type, args.rule, args.limit)
        return 0
    if args.agreement:
        return agreement(rows, args.agreement)
    if args.rulings_sheet:
        print(f"added {update_rulings_sheet(rows)} unresolved answers to {RULINGS.relative_to(ROOT)}; fill in their verdicts and re-score")
        return 0
    if args.hand_sample:
        if args.hand_out.exists():
            print(f"{args.hand_out} exists; refusing to overwrite a sheet that may hold hand grades (pass --hand-out)", file=sys.stderr)
            return 1
        print(f"wrote {hand_sample(rows, args.hand_sample, int(load_config()['seed']), args.hand_out)}")
        return 0
    exclude = () if args.include_not_applicable else HEADLINE_EXCLUDED
    intervals = (bootstrap_intervals(headline(rows, exclude), args.ci_replicates, int(load_config()["seed"]),
                                     args.ci_cluster) if args.ci_replicates > 0 else None)
    if not args.no_write:
        write_outputs(rows, intervals, exclude)
    print(summary_md(rows, intervals, exclude))
    if not args.no_write:
        print(f"wrote {(SCORES / 'scores.jsonl').relative_to(ROOT)}, summary.md" + (" and intervals.csv" if intervals else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
