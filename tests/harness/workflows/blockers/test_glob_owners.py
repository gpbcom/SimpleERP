"""A blocking file under a task's ``files`` glob has that task as its owner (TKT-19, L-37, L-44).

On 2026-12-04 T1.46 stopped in wave 4. K16 was blocked by schema enums that K17 creates in wave 5, and K17 owns
``backend/models/src/erp_models/schema/requests/**``. The workflow's ``ownersOf`` read that glob as a literal prefix,
found no owner, and stopped the run for a plan change, where L-37 counts a task blocked only by a later wave as done.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List

from pydantic import JsonValue

from tests.harness.workflows.helpers import DONE, RUN, TASKS, calls_of, gate_commands, simulate, step

SCHEMA = "backend/models/src/erp_models/schema/requests"
ENUMS = f"{SCHEMA}/right_change/enums.py"
PROBLEM = "AgentPermission must exist in erp_models first."


def blocked(*files: str) -> Dict[str, JsonValue]:
    return {**DONE, "status": "blocked", "blocked_by": [{"file": f, "problem": PROBLEM} for f in files]}


def plan_with(task: Dict[str, JsonValue]) -> Dict[str, Dict[str, JsonValue]]:
    tasks: List[Dict[str, JsonValue]] = [*TASKS, task]
    return gate_commands(**{"plan.py outline": step([json.dumps(tasks)])})


class TestGlobOwners:
    def test_t1_46_a_file_under_a_later_wave_s_glob_counts_the_blocked_task_as_done(self, tmp_path: Path) -> None:
        later = {"id": "K03", "title": "Schema", "agent": "implementer", "depends_on": ["K02"], "wave": 3}
        commands = plan_with({**later, "files": [f"{SCHEMA}/**"]})
        ran = simulate(tmp_path, RUN, commands, {"implementer": [blocked(ENUMS), DONE]})
        assert "stopped" not in ran["result"]
        assert any("blocked only by files of later waves" in line for line in ran["logs"])
        assert [c["label"] for c in calls_of(ran, "implementer")] == ["K02 implementer", "K03 implementer"]

    def test_a_file_under_an_earlier_wave_s_glob_goes_to_its_owner(self, tmp_path: Path) -> None:
        earlier = {"id": "K00", "title": "Fixtures", "agent": "test-writer", "depends_on": [], "wave": 1}
        commands = plan_with({**earlier, "files": ["tests/fixtures/*/data/**"]})
        ran = simulate(tmp_path, RUN, commands, {"implementer": [blocked("tests/fixtures/one/data/a.json"), DONE]})
        assert "stopped" not in ran["result"]
        assert "K00 test-writer (fix)" in [c["label"] for c in calls_of(ran, "test-writer")]

    def test_a_glob_owns_no_sibling_folder(self, tmp_path: Path) -> None:
        later = {"id": "K03", "title": "Schema", "agent": "implementer", "depends_on": ["K02"], "wave": 3}
        commands = plan_with({**later, "files": [f"{SCHEMA}/**"]})
        sibling = "backend/models/src/erp_models/schema/responses/copy_summary/enums.py"
        ran = simulate(tmp_path, RUN, commands, {"implementer": blocked(sibling)})
        assert f"{sibling} blocks K02" in str(ran["result"]["stopped"])
