"""Scorer rules (tempochart.eval.score), on answer forms seen in the Dec 2 trial and the Dec 6 full run."""

from __future__ import annotations

import pytest

from tempochart.eval.score import (
    Context,
    bootstrap_intervals,
    extract,
    parse_number,
    parse_periods,
    periods_shown,
    question_options,
    says_not_applicable,
    score_answer,
)


def ctx(answer_type: str, gold, *, text: str = "Question?", question_type: str = "comparison", unit=None,
        scoring=None, span=None, options=None, labels=None, members=(), periods=None) -> Context:
    g = {"qid": "x_1_q01", "answer_type": answer_type, "question_type": question_type, "gold": gold,
         "display": str(gold), "unit": unit, "scoring": scoring, "span": span, "options": options,
         "labels": labels or {}}
    return Context(g, {"qid": "x_1_q01", "chart_id": "x_1", "text": text}, set(members), periods, False)


def verdict(ans: str, c: Context) -> str:
    return score_answer(ans, c).verdict


# ----------------------------------------------------------------------------- extraction


@pytest.mark.parametrize("content,finish,expected", [
    ("Reasoning...\n<answer>42</answer>", "stop", ("42", "tag")),
    ("<answer>1</answer> then <answer> 2 </answer>", "stop", ("2", "tag")),
    ("text <answer>B", "stop", ("B", "tag_unclosed")),
    ("Edmonton is not shown on the chart.", "stop", ("Edmonton is not shown on the chart.", "last_line")),
    ("lots of thinking\n\n400\n", "stop", ("400", "last_line")),
    ("<answer>7</answer>", "length", (None, "token_limit")),
    ("", "stop", (None, "empty")),
])
def test_extract(content, finish, expected):
    assert extract({"content": content, "finish_reason": finish}) == expected


# ----------------------------------------------------------------------------- numeric


def test_parse_number_forms():
    assert parse_number("1,234.5").value == 1234.5
    assert parse_number("−3.2").value == -3.2
    assert parse_number("$45.8 billion").scale == 1e9
    assert parse_number("Approximately **435 thousand persons**.").value == 435
    assert parse_number("about 1,300 million in Sep 2026").kind == "single"  # the date is not a second number
    assert parse_number("20–25").kind == "range"
    assert parse_number("between 20 and 25").kind == "range"
    assert parse_number("12 or 13").kind == "range"
    assert parse_number("no number").kind == "none"


@pytest.mark.parametrize("ans,expected", [
    ("1200", "correct"), ("1,250", "correct"), ("1.2 million", "correct"), ("1,200 thousand", "correct"),
    ("1300", "wrong"), ("1150–1250", "wrong"), ("Cannot be determined", "wrong"),
])
def test_numeric_relative(ans, expected):
    assert verdict(ans, ctx("numeric", 1200.0, unit="thousands of persons", scoring="relative")) == expected


def test_numeric_span_tolerance():
    c = ctx("numeric", 2.0, unit="percentage points", scoring="span", span=40.0)  # +-2 points
    assert verdict("3.9", c) == "correct"
    assert verdict("4.1", c) == "wrong"


def test_numeric_zero_gold_needs_exact():
    c = ctx("numeric", 0.0, unit="provinces", scoring="relative")
    assert verdict("0", c) == "correct"
    assert verdict("1", c) == "wrong"


def test_numeric_flags():
    v = score_answer("405800", ctx("numeric", 405.8, unit="thousands of persons", scoring="relative"))
    assert v.verdict == "wrong" and "scale_error_x0.001" in v.flags
    v = score_answer("-5", ctx("numeric", 5.0, unit="percent", scoring="relative"))
    assert v.verdict == "wrong" and "sign_error" in v.flags
    # a wide span must not make 20 x 0.001 look like a scale error of 2.9
    v = score_answer("20", ctx("numeric", 2.934, unit="thousands of units", scoring="span", span=60.0))
    assert v.flags == []


# ----------------------------------------------------------------------------- multiple choice / binary

OPTS = {"A": "212", "B": "230", "C": "248", "D": "266"}


@pytest.mark.parametrize("ans,expected", [
    ("C", "correct"), ("(C)", "correct"), ("C) 248", "correct"), ("Option C", "correct"), ("c", "correct"),
    ("248", "correct"), ("D", "wrong"), ("230", "wrong"), ("E", "wrong"),
])
def test_multiple_choice(ans, expected):
    assert verdict(ans, ctx("multiple_choice", "C", options=OPTS)) == expected


def test_multiple_choice_percent_option_text():
    opts = {"A": "+2%", "B": "+4%", "C": "+6%"}
    assert verdict("+4%", ctx("multiple_choice", "B", options=opts)) == "correct"
    assert verdict("B) +4%", ctx("multiple_choice", "B", options=opts)) == "correct"


@pytest.mark.parametrize("ans,gold,expected", [
    ("Yes", "Yes", "correct"), ("**Yes.**", "Yes", "correct"), ("True", "Yes", "correct"),
    ("No, it is lower", "Yes", "wrong"), ("False", "False", "correct"), ("no", "False", "correct"),
])
def test_binary(ans, gold, expected):
    assert verdict(ans, ctx("binary", gold)) == expected


# ----------------------------------------------------------------------------- not applicable


@pytest.mark.parametrize("ans", [
    "Not shown on the chart", "N/A", "not mentioned", "Cannot be determined from the chart.",
    "Edmonton is not shown on the chart.", "The chart does not show a separate Caribbean category.",
    "Information not available", "Data not available", "not provided",
    "Not shown—the chart displays temporary employees, not permanent employees.",
    # Muse Glimmer's phrasings (2026-12-07)
    "Fish is not a category shown on the chart", "No Fish series is displayed in the chart",
    "No gold holdings step is present in the chart", "Montréal is not among the nine cities shown on the chart",
    "Montréal is not one of the nine cities displayed in the chart", "Southern Europe is not a region that appears on the chart.",
    "There is no provincial bonds series shown – the chart is Bank of Canada holdings only",
    "The chart displays only manufacturing sales rank; no dollar values are shown",
    "No Canada-wide average is shown; the chart only displays provincial averages",
])
def test_not_applicable_phrases(ans):
    assert says_not_applicable(ans)
    assert verdict(ans, ctx("categorical", "Not Applicable", question_type="not_applicable")) == "correct"


@pytest.mark.parametrize("ans", ["0%", "0", "Approximately $42.7 per hour", "Toronto: 11.3 billion dollars", "Ontario"])
def test_not_applicable_answered_anyway(ans):
    c = ctx("categorical", "Not Applicable", question_type="not_applicable", members={"Ontario", "Quebec"})
    assert verdict(ans, c) == "wrong"


def test_not_applicable_said_for_a_real_question():
    c = ctx("categorical", "Ontario", question_type="rank", members={"Ontario", "Quebec"})
    assert verdict("Not shown", c) == "wrong"
    assert verdict("None", c) == "wrong"


# ----------------------------------------------------------------------------- periods


def grid(first: str, last: str, n: int, step: int):
    return periods_shown({"first_period": first, "latest_period": last, "n_periods": n, "period_step": step})[0]


def test_parse_periods():
    assert parse_periods("Jan 2026") == [(2026, 1)]
    assert parse_periods("January 2026") == [(2026, 1)]
    assert parse_periods("2026-01") == [(2026, 1)]
    assert parse_periods("Sept. 2025") == [(2025, 9)]
    assert parse_periods("Mar") == [(None, 3)]
    assert parse_periods("2024") == [(2024, None)]
    assert parse_periods("The answer may be large") == []  # "may" only counts in a short answer


@pytest.mark.parametrize("ans,expected", [
    ("Jan 2026", "correct"), ("January 2026", "correct"), ("2026-01", "correct"), ("Feb 2026", "wrong"),
    ("Jan", "wrong"),       # Jan 2025 is shown too
    ("2026", "wrong"),      # several months of 2026 are shown
    ("Oct 2025, Jan 2026 (tied)", "unresolved"),
])
def test_period_monthly(ans, expected):
    c = ctx("categorical", "2026-01-01T00:00:00", question_type="extreme_of_calculation", periods=grid("2024-12", "2026-11", 24, 1))
    assert verdict(ans, c) == expected


def test_period_one_per_year_accepts_the_year():
    c = ctx("categorical", "2024-11-01T00:00:00", question_type="extreme_of_calculation", periods=grid("1982-11", "2026-11", 45, 12))
    assert verdict("2024", c) == "correct"
    assert verdict("2023", c) == "wrong"


def test_periods_shown_superset_for_uneven_grid():
    shown, approx = periods_shown({"first_period": "2014-12", "latest_period": "2026-11", "n_periods": 96, "period_step": 1})
    assert approx and (2020, 7) in shown


# ----------------------------------------------------------------------------- members and phrases


PROV_LABELS = {"Ontario": "ON", "Quebec": "QC", "Alberta": "AB"}


@pytest.mark.parametrize("ans,expected", [
    ("ON", "correct"), ("Ontario", "correct"), ("Ont.", "correct"), ("ontario (ON)", "correct"),
    ("QC", "wrong"), ("Alberta", "wrong"),
])
def test_member_label_or_name(ans, expected):
    c = ctx("categorical", "Ontario", question_type="rank", labels=PROV_LABELS, members=set(PROV_LABELS))
    assert verdict(ans, c) == expected


def test_member_forms():
    labels = {"Metals and Minerals": "Metals & minerals", "Energy": "Energy", "Northern Europe": "Northern\nEurope",
              "Toronto, Ontario": "Toronto", "Electronics and appliances retailers [4492]": "Electronics & appliances"}
    c = lambda gold: ctx("categorical", gold, question_type="rank", labels=labels, members=set(labels))  # noqa: E731
    assert verdict("Metals &amp; minerals", c("Metals and Minerals")) == "correct"
    assert verdict("Northern Europe", c("Northern Europe")) == "correct"
    assert verdict("Toronto", c("Toronto, Ontario")) == "correct"
    assert verdict("Electronics and appliances retailers", c("Electronics and appliances retailers [4492]")) == "correct"
    assert verdict("Energy", c("Metals and Minerals")) == "wrong"


@pytest.mark.parametrize("text,gold,ans,expected", [
    ("Is the latest value closer to the top bar or the bottom bar?", "the bottom bar", "bottom bar", "correct"),
    ("Is the latest value closer to the top bar or the bottom bar?", "the bottom bar", "the top bar", "wrong"),
    ("Is the latest value closer to its highest value or its lowest value in that window?", "its lowest value", "lowest value", "correct"),
    ("Is the share held by the two largest rectangles above or below 68%?", "above", "above 68%", "correct"),
    ("Is the share held by the two largest rectangles above or below 68%?", "above", "below 68%", "wrong"),
    ('Did it grow more over the last ten years or the ten years before that? Answer "the last ten years" or "the ten years before that".',
     "the ten years before that", "the last ten years", "wrong"),
    ("Is the Hong Kong dollar's value closer to the left edge of its box or the right edge of its box?",
     "the right edge of its box", "right edge", "correct"),
    ("Which is further from its median: the Que. marker or the Man. marker?", "the Man. marker", "Man.", "correct"),
    ("Is the gap larger or smaller than the gap between QC and NB?", "larger", "Neither; they are the same.", "wrong"),
    ("Does the bar represent more than half or less than half as many visitors?", "more than half", "less than half", "wrong"),
    ("Does the bar represent more than half or less than half as many visitors?", "more than half", "More than half", "correct"),
    ("Was Windsor ranked above Québec in at least half of them or in fewer than half of them?", "at least half of them",
     "fewer than half of them", "wrong"),
])
def test_either_or(text, gold, ans, expected):
    assert verdict(ans, ctx("categorical", gold, text=text, question_type="either_or")) == expected


def test_question_options():
    assert question_options("Is it above or below 63%?", ["below"]) == ("below", "above")
    assert question_options("closer to the highest bar or the lowest bar?", ["the lowest bar"]) == ("the lowest bar", "the highest bar")
    assert question_options('closer to that of "Sports" or to that of "Beer, wine & liquor"?', ["Sports"]) == ("sports", "beer, wine & liquor")
    assert question_options("Is it more than half or less than half as many?", ["more than half"]) == ("more than half", "less than half")
    assert question_options("Which region is it?", ["Europe"]) is None


# ----------------------------------------------------------------------------- confidence intervals


def synthetic_rows(acc_by_cell: dict[tuple[str, str], list[list[bool]]]) -> list[dict]:
    """acc_by_cell[(model, test_set)] = per chart, the correctness of its questions."""
    rows = []
    for (m, ts), charts in acc_by_cell.items():
        for c, qs in enumerate(charts):
            for j, ok in enumerate(qs):
                rows.append({"model": m, "test_set": ts, "qid": f"c{c}_q{j}", "chart_id": f"c{c}", "table_id": f"t{c % 3}",
                             "answer_type": "numeric" if j % 2 else "binary", "correct": ok})
    return rows


def by_key(ivs):
    return {(i["model"], i["test_set"], i["answer_type"]): i for i in ivs}


def test_bootstrap_interval_per_cell():
    charts = [[True] * 8 + [False] * 2 if c % 2 else [True] * 4 + [False] * 6 for c in range(40)]  # 60% overall
    rows = synthetic_rows({("A", "latest"): charts, ("A", "pre_cutoff"): charts[:5], ("B", "latest"): [[True] * 10] * 40})
    iv = by_key(bootstrap_intervals(rows, replicates=2000, seed=1))
    acc = iv[("A", "latest", "all")]
    assert acc["estimate"] == pytest.approx(0.6) and acc["lo"] < 0.6 < acc["hi"] and acc["n_clusters"] == 40
    assert iv[("A", "pre_cutoff", "all")]["n"] == 50  # a partial cell: over the questions answered so far
    assert iv[("B", "latest", "all")]["lo"] == iv[("B", "latest", "all")]["hi"] == 1  # all correct: no spread
    assert ("A", "latest", "numeric") in iv and len(iv) == 9  # 3 cells x (overall + 2 answer types)


def test_bootstrap_clustering_widens_correlated_cells():
    # whole charts right or wrong: 40 independent units, not 400
    charts = [[c % 2 == 0] * 10 for c in range(40)]
    rows = synthetic_rows({("A", "latest"): charts})
    width = {c: (lambda i: i["hi"] - i["lo"])(by_key(bootstrap_intervals(rows, 2000, 1, c))[("A", "latest", "all")])
             for c in ("chart", "question")}
    assert width["chart"] > 2 * width["question"]
