"""``checks.py`` writes its whole verdict to ``verdict.json``, and ``verdict.py`` prints it in pages (L-93, TKT-6).

Notes:
    On T1.57 (2026-12-11) the verdict, one JSON line of more than 80 failures, was cut by the verifier's Bash tool, and
    the workflow routed the 6 failures the verifier could read. The workflow now reads the verdict from the file, a page
    at a time, each page small enough for a runner to relay whole. ``uv`` is a stand-in on the ``PATH`` that fails every
    ruff check on the 80 files the ticket changed, and records whether a verdict was on disk when it ran.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Tuple

from erp_harness.checks.verdicts.verdict_pages import VerdictPages
from erp_harness.models.json_types import JsonTypes
from tests.harness.checks.pre_push.helpers import SCRIPTS, copy_checks, git

TICKET = "T9.93"
FILES = [f"tests/adapters/test_adapter_{n:02d}.py" for n in range(80)]
VERDICT = f"docs/tickets/{TICKET}/tests-evidences/verdict.json"
STAND_IN = """#!{python}
import json, os, sys
with open({log!r}, "a", encoding="utf-8") as log:
    log.write(json.dumps({{"argv": sys.argv[1:], "verdict": os.path.exists({verdict!r})}}) + "\\n")
if "ruff" in sys.argv:
    for path in {files!r}:
        print("I001 [*] Import block is un-sorted or un-formatted")
        print("  --> " + path + ":1:1")
    sys.exit(1)
"""


def a_ticket_with_eighty_failing_files(tmp_path: Path) -> Tuple[Path, Path, Path]:
    """Return a repository whose ticket changed 80 test files, the folder of the stand-in ``uv`` and its log.

    Args:
        tmp_path (Path): The test's folder.

    Returns:
        Tuple[Path, Path, Path]: The repository, the tools folder and the log of the stand-in.
    """
    repo = tmp_path / "main"
    log = tmp_path / "tools.log"
    repo.mkdir()
    git(repo, "init", "-q", "-b", "develop")
    verdict_command = (SCRIPTS / "tickets" / "verify" / "verdict.py").read_text(encoding="utf-8")
    copy_checks(repo, {".claude/scripts/tickets/verify/verdict.py": verdict_command, "tests/conftest.py": ""})
    (repo / ".claude" / "scripts" / "tickets" / "ticket_refs.py").write_text("", encoding="utf-8")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "base")
    for path in FILES:
        (repo / path).parent.mkdir(parents=True, exist_ok=True)
        (repo / path).write_text("VALUE = 1\n", encoding="utf-8")
    state = repo / ".git" / "erp" / TICKET
    state.mkdir(parents=True)
    (state / "state.json").write_text(json.dumps({"ticket": TICKET, "paths": ["tests/"]}), encoding="utf-8")
    tools = tmp_path / "bin"
    tools.mkdir()
    script = tools / "uv"
    script.write_text(
        STAND_IN.format(python=sys.executable, log=str(log), verdict=str(repo / VERDICT), files=FILES),
        encoding="utf-8",
    )
    script.chmod(0o755)
    return repo, tools, log


def run(repo: Path, tools: Path, script: str, *args: str) -> Tuple[int, List[str]]:
    """Run a command file of ``.claude/scripts/tickets/`` in the repository, with the stand-in tools first on the PATH.

    Args:
        repo (Path): The repository.
        tools (Path): The folder of the stand-in tools.
        script (str): The command file.
        args (str): Its arguments.

    Returns:
        Tuple[int, List[str]]: The exit code and the lines printed on stdout.
    """
    env: Dict[str, str] = {**os.environ, "PATH": f"{tools}{os.pathsep}{os.environ['PATH']}"}
    result = subprocess.run(
        [sys.executable, str(repo / ".claude" / "scripts" / "tickets" / script), *args],
        cwd=repo,
        capture_output=True,
        text=True,
        check=False,
        env=env,
        timeout=300,
    )
    return result.returncode, result.stdout.splitlines()


def read_pages(repo: Path, tools: Path) -> List[List[str]]:
    """Read every page of the verdict with ``verdict.py page``, as the workflow's runners do.

    Args:
        repo (Path): The repository.
        tools (Path): The folder of the stand-in tools.

    Returns:
        List[List[str]]: The lines of each page.
    """
    code, first = run(repo, tools, "verify/verdict.py", "page", "--ticket", TICKET, "--page", "1")
    assert code == 0, first
    pages = [first]
    for number in range(2, json.loads(first[0])["pages"] + 1):
        code, lines = run(repo, tools, "verify/verdict.py", "page", "--ticket", TICKET, "--page", str(number))
        assert code == 0, lines
        pages.append(lines)
    return pages


class TestChecksVerdictFile:
    """The whole verdict of ``checks.py``, on disk and in pages."""

    def test_the_verdict_file_holds_every_failure_checks_py_printed(self, tmp_path: Path) -> None:
        """Check that ``verdict.json`` is the verdict printed, with one failure per file for each ruff check.

        Args:
            tmp_path (Path): The test's folder.
        """
        repo, tools, _ = a_ticket_with_eighty_failing_files(tmp_path)
        code, lines = run(repo, tools, "checks.py", "--ticket", TICKET)
        assert code == 1
        printed: JsonTypes.Object = json.loads(lines[-1])
        written = json.loads((repo / VERDICT).read_text(encoding="utf-8"))
        assert written == printed
        failures = written["failures"]
        assert sorted(f["file"] for f in failures if f["check"] == "ruff check") == FILES
        assert sorted(f["file"] for f in failures if f["check"] == "ruff format") == FILES

    def test_the_pages_hold_every_failure_once_each_small_enough_for_a_runner(self, tmp_path: Path) -> None:
        """Check that the pages of a 160-failure verdict hold each failure once, each page under its budget.

        Args:
            tmp_path (Path): The test's folder.
        """
        repo, tools, _ = a_ticket_with_eighty_failing_files(tmp_path)
        run(repo, tools, "checks.py", "--ticket", TICKET)
        pages = read_pages(repo, tools)
        assert len(pages) > 1
        read = []
        for page in pages:
            header = json.loads(page[0])
            assert header["count"] == len(page) - 1
            assert header["passed"] is False
            assert len("\n".join(page[1:]).encode("utf-8")) <= VerdictPages.PAGE_BYTES
            read.extend(json.loads(line) for line in page[1:])
        written = json.loads((repo / VERDICT).read_text(encoding="utf-8"))["failures"]
        assert json.loads(pages[0][0])["total"] == len(written) == len(read)
        assert [item["n"] for item in read] == list(range(len(written)))
        assert [(item["check"], item["file"]) for item in read] == [(f["check"], f["file"]) for f in written]

    def test_the_verdict_of_an_earlier_run_is_gone_while_the_checks_run(self, tmp_path: Path) -> None:
        """Check that ``checks.py`` removes the last verdict before its checks, so a run that dies leaves none.

        Args:
            tmp_path (Path): The test's folder.
        """
        repo, tools, log = a_ticket_with_eighty_failing_files(tmp_path)
        (repo / VERDICT).parent.mkdir(parents=True, exist_ok=True)
        (repo / VERDICT).write_text(json.dumps({"passed": False, "failures": []}), encoding="utf-8")
        run(repo, tools, "checks.py", "--ticket", TICKET)
        entries = [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]
        assert entries
        assert not any(entry["verdict"] for entry in entries)

    def test_without_a_verdict_the_page_command_says_so_and_exits_1(self, tmp_path: Path) -> None:
        """Check that ``verdict.py page`` exits 1 when no verdict is on disk, so the workflow keeps the verifier's.

        Args:
            tmp_path (Path): The test's folder.
        """
        repo, tools, _ = a_ticket_with_eighty_failing_files(tmp_path)
        code, lines = run(repo, tools, "verify/verdict.py", "page", "--ticket", TICKET, "--page", "1")
        assert code == 1
        assert lines
        assert lines[0].startswith("No verdict")

    def test_a_page_the_verdict_lacks_and_wrong_arguments_exit_2(self, tmp_path: Path) -> None:
        """Check that a page past the last one and a wrong ticket ID are refused.

        Args:
            tmp_path (Path): The test's folder.
        """
        repo, tools, _ = a_ticket_with_eighty_failing_files(tmp_path)
        run(repo, tools, "checks.py", "--ticket", TICKET)
        assert run(repo, tools, "verify/verdict.py", "page", "--ticket", TICKET, "--page", "99")[0] == 2
        assert run(repo, tools, "verify/verdict.py", "page", "--ticket", "T9", "--page", "1")[0] == 2
