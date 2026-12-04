from __future__ import annotations

# Standard library imports
import os
from pathlib import Path

# Third-party imports
import pytest

# First-party imports
from erp_harness.tickets.group.group_report import GroupReport
from tests.harness.tickets.helpers import NEXT, add_remote, make_repo


def stub_gh(base: Path, monkeypatch: pytest.MonkeyPatch, pull_requests: str, checks: str) -> None:
    """Put first on PATH a ``gh`` that prints what the real one prints once its ``--jq`` filter has run."""
    tools = base / "tools"
    tools.mkdir()
    gh = tools / "gh"
    gh.write_text(
        "#!/bin/sh\n"
        'case "$1" in\n'
        f'  pr) printf "%s\\n" "{pull_requests}" ;;\n'
        f'  api) printf "%s\\n" "{checks}" ;;\n'
        "esac\n",
        encoding="utf-8",
    )
    gh.chmod(0o755)
    monkeypatch.setenv("PATH", f"{tools}{os.pathsep}{os.environ['PATH']}")


class TestGroupReport:
    def test_a_branch_without_an_open_pull_request_shows_no_pull_request(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        main = make_repo(tmp_path)
        add_remote(main)
        stub_gh(tmp_path, monkeypatch, "null null", "")
        assert GroupReport().pull_request_line(main, NEXT) == ""

    def test_an_open_pull_request_shows_its_number_and_its_checks(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        main = make_repo(tmp_path)
        add_remote(main)
        stub_gh(tmp_path, monkeypatch, "1055 796aa906b", "success=3 pending=1")
        assert GroupReport().pull_request_line(main, NEXT) == " · #1055 ✅3 ❌0 ⏳1 ⏭️0"
