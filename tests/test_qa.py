from collections import Counter

import pandas as pd
import pytest

from tempochart.qa import gen, prompts, validate

RESPONSE = '''thinking...
<question n="1">
<question_type>rank</question_type>
<answer_type>categorical</answer_type>
<text>Which branch ranks second in loans in the most recent month shown?</text>
```python
def answer(data):
    return "Riverside"
```
</question>

<question n="2">
<question_type>trend</question_type>
<answer_type>multiple_choice</answer_type>
<text>How do loans in the most recent month shown compare with a year earlier?
A) Higher
B) Lower
C) Within 1%</text>
```python
def answer(data):
    return "A"
```
</question>
'''


def test_plan_is_balanced_and_keeps_trend_off_latest_period_charts():
    modes = {f"t{i:02d}_{j}": ("time_axis" if (i + j) % 5 < 3 else "latest_period") for i in range(25) for j in range(4)}
    plans = prompts.plan_questions(modes, n=10, max_per_type=2, seed=1)
    counts = Counter(t for p in plans.values() for t in p)
    assert set(counts) == set(prompts.QUESTION_TYPES)
    assert max(counts.values()) - min(counts.values()) <= 2
    assert all(len(p) == 10 and max(Counter(p).values()) <= 2 for p in plans.values())
    assert not any("trend" in plans[c] for c, m in modes.items() if m != "time_axis")
    assert plans == prompts.plan_questions(modes, n=10, max_per_type=2, seed=1)  # deterministic


def test_plan_keeps_fixed_plans_and_gives_two_period_charts_at_most_one_trend():
    old = {f"a{i}": ("time_axis" if i % 2 else "latest_period") for i in range(20)}
    fixed = prompts.plan_questions(old, n=10, max_per_type=2, seed=1)
    new = {f"b{i:02d}": ("time_axis", "latest_period", "two_period", "window")[i % 4] for i in range(40)}
    plans = prompts.plan_questions(old | new, n=10, max_per_type=2, seed=1, fixed=fixed)
    assert {c: plans[c] for c in old} == fixed
    for c, m in new.items():
        k = plans[c].count("trend")
        assert len(plans[c]) == 10 and max(Counter(plans[c]).values()) <= 2
        assert k <= {"time_axis": 2, "two_period": 1}.get(m, 0)
        assert m != "time_axis" or k >= 1


def test_current_plan_keeps_saved_plans():
    import json

    plans = prompts.current_plan()
    assert len(plans) == 200
    assert all(json.loads((prompts.path("qa") / f"{c}.json").read_text())["plan"] == p for c, p in plans.items())
    assert json.loads((prompts.path("qa") / "plan.json").read_text()) == plans


def test_saved_prompts_match_and_special_types_carry_notes():
    plans = prompts.current_plan()
    for c, p in prompts.chart_modules().items():
        info = prompts.chart_info(p)
        text = prompts.chart_prompt(info, plans[c])
        notes = f"## Asking about this chart type ({info['chart_type']})" in text
        assert notes == (info["chart_type"] in prompts.SPECIAL_TYPES)
        if info["chart_type"] not in prompts.SPECIAL_TYPES:
            assert text == (prompts.path("qa") / "prompts" / f"{c}.md").read_text()


def test_parse_response_splits_options_and_reports_missing():
    qs, problems = gen.parse_response(RESPONSE, "99_1", ["rank", "trend", "range"])
    assert [q["id"] for q in qs] == ["99_1_q01", "99_1_q02"]
    assert qs[1]["options"] == {"A": "Higher", "B": "Lower", "C": "Within 1%"}
    assert qs[1]["stem"].endswith("a year earlier?")
    assert problems == ["missing questions [3]"]


def _q(**kw):
    base = {"question_type": "comparison", "answer_type": "binary", "unit": None, "options": None}
    base.update(kw)
    base.setdefault("stem", base["text"])
    return base


@pytest.mark.parametrize("text,needle", [
    ("Was the value higher in 2024 than a year earlier?", "year"),
    ("What was the value in March of the most recent year shown?", "month"),
    ("What does the code select in the most recent month shown?", "internals"),
])
def test_check_text_rejects_dates_and_internals(text, needle):
    errs, _ = validate.check_text(_q(text=text), "time_axis")
    assert any(needle in e for e in errs)


def test_check_text_warns_when_latest_period_is_not_named():
    _, warns = validate.check_text(_q(text="Did loans rise over the periods shown?"), "time_axis")
    assert warns
    _, warns = validate.check_text(_q(text="Did loans rise over the last 12 months shown?"), "time_axis")
    assert not warns


def test_check_code():
    assert validate.check_code("def answer(data):\n    return 1\n") == []
    errs = validate.check_code("import os\ndef answer(data):\n    return data[data.year == 2024]\n")
    assert any("os" in e for e in errs) and any("2024" in e for e in errs)
    assert validate.check_code("def f(x):\n    return 1\n") == ["no top-level def answer(data)"]


def test_normalize():
    data = pd.DataFrame({"REF_DATE": ["2025-01", "2025-02"], "period_start": pd.to_datetime(["2025-01-01", "2025-02-01"]),
                         "Branch": ["Riverside", "Hilltop"], "VALUE": [1.0, 2.0]})
    labels = {"Riverside": "River"}
    assert validate.normalize(_q(text="True or false: x.", answer_type="binary"), True, data, labels) == ("True", "True")
    assert validate.normalize(_q(text="Is x?", answer_type="binary"), "No", data, labels) == ("No", "No")
    assert validate.normalize(_q(text="x", answer_type="numeric", unit="times"), 2, data, labels)[0] == 2.0
    assert validate.normalize(_q(text="x", answer_type="categorical"), "Riverside", data, labels) == ("Riverside", "River")
    assert validate.normalize(_q(text="x", answer_type="categorical"), pd.Timestamp("2025-02-01"), data, labels)[1] == "2025-02"
    mc = _q(text="x\nA) a\nB) b\nC) c", answer_type="multiple_choice", options={"A": "a", "B": "b", "C": "c"}, stem="x")
    assert validate.normalize(mc, "B", data, labels) == ("B", "B) b")
    na = _q(text="What was x?", answer_type="categorical", question_type="not_applicable")
    assert validate.normalize(na, "Not Applicable", data, labels)[0] == "Not Applicable"
    for q, v in [(_q(text="x", answer_type="numeric"), True), (mc, "D"), (_q(text="Is x?", answer_type="binary"), "True"),
                 (_q(text="x", answer_type="categorical"), "Elsewhere"), (na, "No"), (_q(text="x", answer_type="numeric"), None)]:
        with pytest.raises(ValueError):
            validate.normalize(q, v, data, labels)


def test_check_text_allows_the_word_value():
    errs, _ = validate.check_text(_q(text="What is its value in the most recent month shown?"), "time_axis")
    assert errs == []
    errs, _ = validate.check_text(_q(text="What is VALUE in the most recent month shown?"), "time_axis")
    assert errs


def _monthly(n=14, latest_value=150.0):
    ps = pd.date_range("2024-01-01", periods=n, freq="MS")
    vals = [100.0 + i for i in range(n - 1)] + [latest_value]
    return pd.DataFrame({"REF_DATE": [p.strftime("%Y-%m") for p in ps], "period_start": ps, "Branch": "Riverside", "VALUE": vals})


def test_helpers_are_deterministic_per_snapshot():
    from tempochart.qa.helpers import choose, numeric_options

    d = _monthly()
    assert choose(d, [1, 2, 3, 4]) == choose(d.copy(), [1, 2, 3, 4])
    picks = {choose(_monthly(n), [1, 2, 3, 4]) for n in range(6, 30)}
    assert len(picks) > 1  # differs across snapshots
    opts, k = numeric_options(d, 147.3, step=10)
    assert opts[k] == 147 and opts == sorted(opts) and len(opts) == 4
    opts, k = numeric_options(d, 12, step=10)  # never below zero for a non-negative value
    assert min(opts) >= 0 and opts[k] == 12


def test_parse_response_reads_unit_and_scoring():
    text = '''<question n="1">
<question_type>range</question_type>
<answer_type unit="books" scoring="span">numeric</answer_type>
<text>How far apart are they in the most recent month shown?</text>
```python
def answer(data):
    return 1.0
```
</question>'''
    (q,), _ = gen.parse_response(text, "99_1", ["range"])
    assert (q["unit"], q["scoring"]) == ("books", "span")


def test_instantiate_fills_placeholders_and_options():
    code = '''
def fill(data):
    opts, _ = numeric_options(data, data["VALUE"].iloc[-1], step=10)
    return {f"o{i}": o for i, o in enumerate(opts)}

def answer(data):
    _, k = numeric_options(data, data["VALUE"].iloc[-1], step=10)
    return "ABCDE"[k]
'''
    text = "What is it in the most recent month shown?\nA) {o0:.0f}\nB) {o1:.0f}\nC) {o2:.0f}\nD) {o3:.0f}"
    stem, opts = gen.split_options(text)
    q = _q(text=text, stem=stem, options=opts, answer_type="multiple_choice", question_type="trend")
    ns = validate.compile_block(code, "99_1_q01")
    d = _monthly()
    shown, c, disp = validate.evaluate(q, ns, d, {}, 5)
    assert "{" not in shown["text"] and disp.endswith(") 150")
    assert validate.placeholders(text) == ["o0", "o1", "o2", "o3"]


def test_helpers_differ_between_questions_with_the_same_salt():
    from tempochart.qa.helpers import for_question

    d = _monthly()
    ks = Counter(for_question(f"c{i}_q09")["numeric_options"](d, 147.3, step=10, salt="q9")[1] for i in range(200))
    assert set(ks) == {0, 1, 2, 3} and min(ks.values()) > 25
    a = for_question("c1_q09")["numeric_options"]
    assert a(d, 147.3, step=10, salt="q9") == a(d.copy(), 147.3, step=10, salt="q9")
    assert for_question("c1_q09")["numeric_options"](d, 147312, step=2000, ndigits=-3)[0][0] % 1000 == 0
