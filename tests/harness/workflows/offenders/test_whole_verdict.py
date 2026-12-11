"""A failed verify routes every failure of ``verdict.json``, never the part of the verdict the verifier read (L-93).

Notes:
    On T1.57 (2026-12-11, run wf_c2071621-51d) ``checks.py`` found more than 80 failures, but its verdict is one JSON
    line that the verifier's Bash tool cut: two rounds in a row the verifier returned 6 failures, only those reached
    their owners, and the run could not converge. The workflow now reads the verdict from ``verdict.json``, a page per
    runner call (``verdict.py page``), and routes from it.
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path
from typing import Dict, List

from pydantic import JsonValue

from erp_harness.checks.verdicts.verdict_pages import VerdictPages
from tests.harness.workflows.helpers import RUN, TICKET, calls_of, gate_commands, js_function, simulate, step

OWNERS = ["K01", "K02", "K03", "K04"]
FILES: Dict[str, List[str]] = {
    owner: [f"backend/devops/tests/storage/part_{owner.lower()}/test_case_{n:02d}.py" for n in range(20)]
    for owner in OWNERS
}
ALL_FILES = [path for owner in OWNERS for path in FILES[owner]]
TASKS: List[Dict[str, JsonValue]] = [
    {
        "id": owner,
        "title": f"Part {owner}",
        "agent": "implementer",
        "depends_on": [],
        "files": list(FILES[owner]),
        "wave": 1,
    }
    for owner in OWNERS
]
VERDICT: Dict[str, JsonValue] = {
    "passed": False,
    "failures": [
        {
            "check": "ruff check",
            "file": path,
            "detail": f"I001 Import block is un-sorted\n  --> {path}:1:1",
            "environment": False,
        }
        for path in ALL_FILES
    ],
    "not_applicable": [],
}
CUT: Dict[str, JsonValue] = {
    "passed": False,
    "failures": [
        {"check": "ruff check", "file": path, "detail": "The tool output was truncated."} for path in ALL_FILES[:6]
    ],
}
PASSED: Dict[str, JsonValue] = {"passed": True, "failures": []}
PAGE_COMMAND = f"verdict.py page --ticket {TICKET} --page"


def page_commands(verdict: Dict[str, JsonValue]) -> Dict[str, Dict[str, JsonValue]]:
    """Return what ``verdict.py page`` prints for each page of a verdict, keyed by its command line.

    Args:
        verdict (Dict[str, JsonValue]): The verdict on disk.

    Returns:
        Dict[str, Dict[str, JsonValue]]: The output of each page's command.
    """
    pages = VerdictPages()
    count = len(pages.pages(verdict))
    assert 1 < count < 10
    return {f"{PAGE_COMMAND} {n}": step(pages.page(verdict, n) or []) for n in range(1, count + 1)}


def fixed_files(ran: Dict[str, JsonValue]) -> List[str]:
    """Return every file the first fix round sent to a fixer.

    Args:
        ran (Dict[str, JsonValue]): The simulated run.

    Returns:
        List[str]: The files of the problems in the fixers' prompts, in order.
    """
    calls = ran["calls"]
    assert isinstance(calls, list)
    labels = [str(c["label"]) for c in calls if isinstance(c, dict)]
    start, end = labels.index("verifier round 1"), labels.index("verifier round 2")
    found: List[str] = []
    for call in calls[start + 1 : end]:
        assert isinstance(call, dict)
        if str(call["label"]).endswith("(fix)"):
            found.extend(path for path in ALL_FILES if f'"file":"{path}"' in str(call["prompt"]))
    return found


def run_with(tmp_path: Path, extra: Dict[str, Dict[str, JsonValue]]) -> Dict[str, JsonValue]:
    """Run the workflow on a plan of four tasks whose verify fails, with the given commands.

    Args:
        tmp_path (Path): The test's folder.
        extra (Dict[str, Dict[str, JsonValue]]): The outputs of further commands, such as the verdict's pages.

    Returns:
        Dict[str, JsonValue]: The simulated run.
    """
    commands = gate_commands(**{"plan.py outline": step([json.dumps(TASKS)]), **extra})
    return simulate(tmp_path, RUN, commands, {"verifier": [CUT, PASSED]})


class TestWholeVerdict:
    """The routing of a verify reads the whole verdict."""

    def test_eighty_failures_reach_their_owners_when_the_verifier_read_six(self, tmp_path: Path) -> None:
        """Check that all 80 failures of the verdict file reach their four owners in the first fix round.

        Args:
            tmp_path (Path): The test's folder.
        """
        ran = run_with(tmp_path, page_commands(VERDICT))
        assert sorted(fixed_files(ran)) == sorted(ALL_FILES)

    def test_each_page_is_read_in_its_own_runner_call(self, tmp_path: Path) -> None:
        """Check that every page of the verdict is asked for once, in its own runner call.

        Args:
            tmp_path (Path): The test's folder.
        """
        pages = page_commands(VERDICT)
        ran = run_with(tmp_path, pages)
        prompts = [str(call["prompt"]) for call in calls_of(ran, "runner")]
        for command in pages:
            assert sum(f"{command} )" in prompt for prompt in prompts) == 1

    def test_a_fixer_is_told_where_the_whole_detail_is(self, tmp_path: Path) -> None:
        """Check that each failure sent to a fixer names its entry in ``verdict.json``.

        Args:
            tmp_path (Path): The test's folder.
        """
        ran = run_with(tmp_path, page_commands(VERDICT))
        fixers = [str(call["prompt"]) for call in calls_of(ran, "implementer") if "Fix only" in str(call["prompt"])]
        assert fixers
        assert all(f"docs/tickets/{TICKET}/tests-evidences/verdict.json" in prompt for prompt in fixers)

    def test_without_a_verdict_file_the_verifier_s_failures_are_routed(self, tmp_path: Path) -> None:
        """Check that when ``verdict.py`` finds no verdict, the failures the verifier returned are still routed.

        Args:
            tmp_path (Path): The test's folder.
        """
        ran = run_with(tmp_path, {f"{PAGE_COMMAND} 1": step(["No verdict: missing."], 1)})
        assert sorted(fixed_files(ran)) == sorted(ALL_FILES[:6])

    def test_a_passing_verify_reads_no_page(self, tmp_path: Path) -> None:
        """Check that a verify that passed costs no runner call for the verdict.

        Args:
            tmp_path (Path): The test's folder.
        """
        commands = gate_commands(**{"plan.py outline": step([json.dumps(TASKS)]), **page_commands(VERDICT)})
        ran = simulate(tmp_path, RUN, commands, {"verifier": [PASSED]})
        assert not [call for call in calls_of(ran, "runner") if PAGE_COMMAND in str(call["prompt"])]

    def test_a_page_relayed_short_is_not_taken(self, tmp_path: Path) -> None:
        """Check that a page whose runner dropped a failure line is refused, so that it is read again.

        Args:
            tmp_path (Path): The test's folder.
        """
        source = js_function(RUN, "verdictPageOf")
        page = VerdictPages().page(VERDICT, 1) or []
        calls = f"[verdictPageOf({json.dumps(page)}), verdictPageOf({json.dumps(page[:-1])})]"
        script = f"{source}\nconsole.log(JSON.stringify({calls}))"
        whole, short = json.loads(
            subprocess.run(["node", "-e", script], capture_output=True, text=True, check=True, timeout=60).stdout
        )
        assert len(whole["failures"]) == whole["header"]["count"]
        assert short is None
