from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List

from pydantic import JsonValue

from tests.harness.workflows.helpers import DONE, RUN, TASKS, TREE, calls_of, gate_commands, simulate, step

LIB = "backend/shared/common-storage-lib"
TABLES = f"{LIB}/tests/tables"
BRACED = f"{TABLES}/{{devops/copy/masked,source/copy/company_source,outbox}}/conftest.py"
BASE = f"{LIB}/src/common_storage_lib/tables/base.py"
REVISION = f"{LIB}/src/common_storage_lib/migrations/devops/versions/revision_0001.py"
EXISTING = ".github/workflows/agent.yml"
PROBLEM = "The fixture must build the tables of the copy schema."
EARLIER: Dict[str, JsonValue] = {"id": "K00", "title": "Tables", "agent": "test-writer", "depends_on": [], "wave": 1}
FAILED: Dict[str, JsonValue] = {
    "passed": False,
    "failures": [{"check": "pytest", "file": "src/a.py", "detail": "test_a fails"}],
}
PASSED: Dict[str, JsonValue] = {"passed": True, "failures": []}


def blocked(*files: str) -> Dict[str, JsonValue]:
    """Return a worker result blocked by the given files.

    Args:
        files (str): The files that block the worker.

    Returns:
        Dict[str, JsonValue]: The blocked result.
    """
    return {**DONE, "status": "blocked", "blocked_by": [{"file": f, "problem": PROBLEM} for f in files]}


def commands_with(owned: List[str], missing: List[str]) -> Dict[str, Dict[str, JsonValue]]:
    """Return the gate commands of a plan where an earlier task owns ``owned``, and the paths the runner finds missing.

    Args:
        owned (List[str]): The files and globs of the earlier task K00.
        missing (List[str]): The paths the check of the main checkout prints as missing.

    Returns:
        Dict[str, Dict[str, JsonValue]]: The gate commands.
    """
    tasks: List[Dict[str, JsonValue]] = [*TASKS, {**EARLIER, "files": list(owned)}]
    return gate_commands(
        **{"plan.py outline": step([json.dumps(tasks)]), "test -e": step([f"ERP_MISSING={p}" for p in missing])}
    )


def labels(ran: Dict[str, JsonValue], agent_type: str) -> List[str]:
    """Return the labels of the calls of one agent type.

    Args:
        ran (Dict[str, JsonValue]): The simulated run.
        agent_type (str): The agent type.

    Returns:
        List[str]: The labels, in call order.
    """
    return [str(c["label"]) for c in calls_of(ran, agent_type)]


class TestBlockerPaths:
    """Tests of the blockers named by a brace path or by a path that does not exist (TKT-19, L-44, L-92).

    Notes:
        - On 2026-12-11 T1.57 stopped twice for a plan change nobody could make. K21 first named three
          ``conftest.py`` files in one brace path, which K04 owns through its globs but which matched no task as
          written. On the re-run it named ``tables/base.py``, where the module is the package ``tables/base/``, and two
          ``revision_0001.py`` that exist nowhere.
    """

    def test_t1_57_a_brace_path_goes_to_the_task_whose_globs_own_its_files(self, tmp_path: Path) -> None:
        """Check that each path of a brace group reaches its owner before the retry, and the run does not stop.

        Args:
            tmp_path (Path): The test's temporary folder.
        """
        owned = [f"{TABLES}/devops/copy/**", f"{TABLES}/source/**", f"{TABLES}/outbox/**"]
        ran = simulate(tmp_path, RUN, commands_with(owned, []), {"implementer": [blocked(BRACED), DONE]})
        assert "stopped" not in ran["result"]
        assert "K00 test-writer (fix)" in labels(ran, "test-writer")
        fix = next(str(c["prompt"]) for c in calls_of(ran, "test-writer") if c["label"] == "K00 test-writer (fix)")
        for name in ("devops/copy/masked", "source/copy/company_source", "outbox"):
            assert f"{TABLES}/{name}/conftest.py" in fix

    def test_a_path_that_does_not_exist_and_no_task_owns_does_not_stop_the_run(self, tmp_path: Path) -> None:
        """Check that a missing path no task owns is set aside for the reviewer and the run goes on to Verify.

        Args:
            tmp_path (Path): The test's temporary folder.
        """
        ran = simulate(tmp_path, RUN, commands_with(["tests/b.py"], [REVISION]), {"implementer": blocked(REVISION)})
        assert "stopped" not in ran["result"]
        assert labels(ran, "implementer") == ["K02 implementer"]
        assert labels(ran, "verifier") == ["verifier round 1"]
        checked = [str(c["prompt"]) for c in calls_of(ran, "runner") if c["label"] == "missing paths Waves"]
        assert len(checked) == 1
        assert f"'{REVISION}'" in checked[0]
        assert [a for a in ran["result"]["assumptions"] if f"Blocker set aside: {REVISION} does not exist" in str(a)]

    def test_t1_57_a_missing_module_goes_to_the_owner_of_its_package(self, tmp_path: Path) -> None:
        """Check that a missing ``x.py`` goes to the task that owns the package ``x/``.

        Args:
            tmp_path (Path): The test's temporary folder.
        """
        table = f"{LIB}/src/common_storage_lib/tables/base/table.py"
        ran = simulate(tmp_path, RUN, commands_with([table], [BASE]), {"implementer": [blocked(BASE), DONE]})
        assert "stopped" not in ran["result"]
        fix = next(str(c["prompt"]) for c in calls_of(ran, "test-writer") if c["label"] == "K00 test-writer (fix)")
        assert table in fix
        assert labels(ran, "implementer") == ["K02 implementer", "K02 implementer"]

    def test_an_existing_file_no_task_owns_still_stops_the_run(self, tmp_path: Path) -> None:
        """Check that a blocker no task owns that names an existing file still stops the run for a plan change.

        Args:
            tmp_path (Path): The test's temporary folder.
        """
        ran = simulate(tmp_path, RUN, commands_with(["tests/b.py"], []), {"implementer": blocked(EXISTING)})
        assert labels(ran, "implementer") == ["K02 implementer"]
        assert f"{EXISTING} blocks K02 ({PROBLEM})" in str(ran["result"]["stopped"])

    def test_a_fixer_blocked_by_a_missing_path_no_task_owns_does_not_stop_the_run(self, tmp_path: Path) -> None:
        """Check that a fixer of a verify round blocked only by a missing path is counted done and Verify goes on.

        Args:
            tmp_path (Path): The test's temporary folder.
        """
        answers = {"implementer": [DONE, blocked(REVISION)], "verifier": [FAILED, PASSED]}
        ran = simulate(tmp_path, RUN, commands_with(["tests/b.py"], [REVISION]), answers)
        assert "blockedBy" not in ran["result"]
        assert labels(ran, "verifier") == ["verifier round 1", "verifier round 2"]

    def test_a_refused_hand_off_with_a_missing_path_still_stops_the_run(self, tmp_path: Path) -> None:
        """Check that a hand-off refused as a whole by a new path no task owns still stops the run (L-44).

        Args:
            tmp_path (Path): The test's temporary folder.
        """
        new = "src/builders/problem_builder.py"
        handoff = [{"task": "K02", "blocked_by": [{"file": new, "problem": PROBLEM}]}]
        printed = {"integrated": [], "refused": [], "added": [], "blocked_handoffs": handoff, "tree": TREE}
        commands = {**commands_with(["tests/b.py"], [new]), "ticket_tree.py integrate": step([json.dumps(printed)])}
        ran = simulate(tmp_path, RUN, commands, {})
        assert f"{new} blocks K02 ({PROBLEM})" in str(ran["result"]["stopped"])
