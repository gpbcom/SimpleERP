"""``efficiency.py`` measures each kind of agent's turns and the agents capped at their turn limit, and ``effort``
compares every role at every effort level, from the turns and effort the timings record (TKT-7, TKT-30, L-81).

TKT-7 changes a role's effort level only after comparing it on live tickets: the level before and the level under
test, each on its own row, with the runs, tokens, turns, agents capped or unfinished and the rounds that failed.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List

from erp_harness.models.json_types import JsonTypes
from tests.harness.efficiency.helpers import FIRST, SECOND, efficiency, make_repo

HEADER = """
| Step | Model | Effort | Turns | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
"""
ROWS = [
    ("✅ K01 test-writer", "🔵 sonnet", "medium", "30", "1.00M"),
    ("🧱 K02 implementer", "🔵 sonnet", "medium", "80 · 🧱 capped at 80 turns", "800k"),
    ("❌ K02 implementer", "🔵 sonnet", "medium", "12 · ended without its result", "200k"),
    ("🔁 verifier round 1", "🟢 haiku", "low", "6", "100k"),
    ("✅ verifier round 2", "🟢 haiku", "low", "4", "80k"),
    ("🔁 reviewer round 1", "🟣 opus", "high", "20", "500k"),
]
STEPS = HEADER + "".join(
    f"| {step} | {model} | {effort} | {turns} | 10:20:00 | 10:25:00 | 5m00s | 0k | 10k | 10k | 10k | **{total}** |\n"
    for step, model, effort, turns, total in ROWS
)
TIMINGS = f"""# {FIRST}: Progress

<!-- timings -->
## ⏱️ Timings

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2020-01-01 10:20:00 |
| 🔁 Workflow runs | 1 |

### 1. ticket-run · 2020-01-01 10:20:00 to 10:40:00 · ⏱️ 20m00s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Waves | 10:20:00 | 10:40:00 | 20m00s | 6 |
{STEPS}<!-- /timings -->
"""


def a_repository(base: Path) -> Path:
    """Return the phase's repository, its first ticket's timings recording turns and effort, its second's not."""
    main = make_repo(base)
    (main / "docs" / "tickets" / FIRST / "PROGRESS.md").write_text(TIMINGS, encoding="utf-8")
    return main


def efforts(main: Path) -> Dict[str, JsonTypes.Object]:
    result = efficiency(main, "effort", "--phase", "P8", "--json")
    assert result.returncode == 0, result.stderr
    found: JsonTypes.Object = json.loads(result.stdout)
    assert found["tickets"] == [FIRST, SECOND]
    rows: List[JsonTypes.Object] = found["rows"]  # type: ignore[assignment]
    return {f"{row['role']} · {row['effort']}": row for row in rows}


class TestEfficiencyTurns:
    def test_collect_gives_each_kind_its_turns_and_its_agents_capped(self, tmp_path: Path) -> None:
        result = efficiency(a_repository(tmp_path), "collect", "--phase", "P8", "--json", "--offline")
        assert result.returncode == 0, result.stderr
        facts = json.loads(result.stdout)
        implementer = facts["kinds"]["implementer"]
        assert (implementer["median_turns"], implementer["max_turns"]) == (12, 80)
        assert (implementer["capped"], implementer["unfinished"]) == (1, 2)
        assert facts["capped"] == 1
        assert facts["tickets"][0]["agents"]["capped"] == 1
        assert facts["tickets"][0]["agents"]["max_turns"] == 80
        assert facts["tickets"][1]["agents"]["max_turns"] is None

    def test_effort_compares_every_role_at_every_level(self, tmp_path: Path) -> None:
        rows = efforts(a_repository(tmp_path))
        implementer = rows["implementer · medium"]
        assert implementer["runs"] == 2
        assert (implementer["median_turns"], implementer["capped"], implementer["unfinished"]) == (12, 1, 2)
        assert implementer["median_tokens"] == 200_000
        assert rows["verifier · low"]["rounds_failed"] == 1
        assert rows["reviewer · high"]["rounds_failed"] == 1
        assert rows["test-writer · medium"]["median_turns"] == 30

    def test_a_step_whose_timings_predate_the_measure_counts_as_not_recorded(self, tmp_path: Path) -> None:
        rows = efforts(a_repository(tmp_path))
        old = rows["implementer · not recorded"]
        assert old["runs"] == 2
        assert old["median_turns"] is None

    def test_the_markdown_gives_the_effort_table_and_the_turns_of_each_kind(self, tmp_path: Path) -> None:
        main = a_repository(tmp_path)
        result = efficiency(main, "effort", "--phase", "P8")
        assert result.returncode == 0, result.stderr
        assert "## Effort levels" in result.stdout
        assert "| implementer | medium | 2 | 200k | 12 | 80 | 1 | 2 | 0 |" in result.stdout
        collected = efficiency(main, "collect", "--phase", "P8", "--offline")
        assert "| Turns (median · largest) | 🧱 Capped |" in collected.stdout
        assert "Agents capped at their turn limit: 1." in collected.stdout
