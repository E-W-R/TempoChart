"""The chart plan (artifacts/charts/plan.json) and the planned charts' prompts."""

from collections import Counter

from tempochart.charts import contract, gen, prompts
from tempochart.charts.plan import FIVE_PLANNED, build, load_plan, table_slots
from tempochart.config import load_config, table_ids

SLOTS = load_plan()


def test_plan_counts():
    assert len(SLOTS) == 120 and len({s.chart_id for s in SLOTS}) == 120
    per_table = Counter(s.table_id for s in SLOTS)
    assert per_table == {t: 5 if t in FIVE_PLANNED else 4 for t in table_ids()}
    libs = load_config()["charts"]["libraries"]
    assert Counter(s.library for s in SLOTS) == {lib: 30 for lib in libs}
    assert {s.chart_type for s in SLOTS} == set(contract.SPECIAL_TYPES)
    maps = [s for s in SLOTS if s.chart_type == "map"]
    assert Counter(s.map_kind for s in maps) == {"heat": 4, "classes": 4}


def test_plan_json_is_what_build_writes():
    import json

    assert json.loads((gen.charts_dir() / "plan.json").read_text()) == build()


def test_every_table_has_eight_charts_in_equal_library_shares():
    ids = {p.stem for p in gen.charts_dir().glob("*_*.py")}
    planned = {s.chart_id for s in SLOTS}
    tables = {s.chart_id for t in table_ids() for s in table_slots(t)}
    assert ids == planned | tables and not planned & tables
    assert Counter(c.split("_")[0] for c in ids) == {t: 8 for t in table_ids()}
    libs = Counter([s.library for s in SLOTS] + [s.library for t in table_ids() for s in table_slots(t)])
    assert set(libs.values()) == {50}


def test_plan_respects_types_and_modes():
    for s in SLOTS:
        assert s.time_mode in contract.SPECIAL_TYPES[s.chart_type][0], s
    for t in table_ids():
        types = [s.chart_type for s in SLOTS if s.table_id == t]
        assert len(types) == len(set(types))


def test_prompts_fill_and_parse():
    assert "$" not in prompts.chart_system_prompt()
    for s in SLOTS:
        text = prompts.chart_prompt(s, "(none)")
        assert "$slot" not in text and "$guide" not in text and f"Slot {s.slot}:" in text


def test_saved_planned_prompts_match_the_raw_records():
    import json

    for s in SLOTS[:10]:
        rec = json.loads(gen.raw_path(s.chart_id).read_text())
        assert (gen.charts_dir() / "prompts" / f"{s.chart_id}.md").read_text() == rec["request"]["user"]


def test_parse_single_ignores_the_slot_number():
    block = '<chart slot="{}"><idea>x</idea>\n```python\npass\n```\n</chart>'
    assert gen.parse_single(block.format(1)) == gen.parse_single(block.format(7)) == ("x", "pass\n")
    assert gen.parse_single("nothing") is None and gen.parse_single(block.format(1) * 2) is None


def test_has_repair_finds_both_record_kinds():
    reps = sorted(p.stem for p in (gen.charts_dir() / "raw").glob("*repair*.json"))
    table = next(r for r in reps if "_repair_" in r)
    planned = next(r for r in reps if r.endswith("_repair") and "_repair_" not in r)
    t, _, n = table.split("_")
    assert gen.has_repair(f"{t}_{n}") and gen.has_repair(planned.removesuffix("_repair"))
