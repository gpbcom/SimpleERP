from __future__ import annotations

import re
from pathlib import Path
from typing import List

import pytest
import typer
from typer.testing import CliRunner

from qa_orchestrator.cli import app

# The commands of §12.3, as `qa --help` and its groups list them.
COMMANDS = [
    "doctor",
    "validate",
    "run",
    "research",
    "approve-dossier",
    "compile",
    "seed",
    "explore",
    "triage",
    "report",
    "outbox",
    "ledger",
]


def plain(text: str) -> str:
    return re.sub(r"\x1b\[[0-9;]*m", "", text)


class TestCli:
    def test_help_lists_every_command_of_section_12_3(self) -> None:
        group = typer.main.get_command(app)
        assert isinstance(group, typer.core.TyperGroup)
        assert list(group.commands) == COMMANDS
        output = plain(CliRunner().invoke(app, ["--help"], terminal_width=200).output)
        for command in COMMANDS:
            assert re.search(rf"\b{command}\b", output), command

    @pytest.mark.parametrize(("group", "command"), [("outbox", "replay"), ("ledger", "sync")])
    def test_the_groups_list_their_commands(self, group: str, command: str) -> None:
        root = typer.main.get_command(app)
        assert isinstance(root, typer.core.TyperGroup)
        sub = root.commands[group]
        assert isinstance(sub, typer.core.TyperGroup)
        assert list(sub.commands) == [command]
        assert command in plain(CliRunner().invoke(app, [group, "--help"], terminal_width=200).output)

    @pytest.mark.parametrize(
        ("arguments", "ticket"),
        [
            (["doctor"], "QA-011"),
            (["run", "--event", "events/P3.json"], "QA-032"),
            (["research", "--persona", "accountant"], "QA-042"),
            (["research", "--inventory"], "QA-041"),
            (["approve-dossier", "--persona", "accountant"], "QA-044"),
            (["compile", "--milestone", "P3"], "QA-052"),
            (["seed", "--milestone", "P3"], "QA-062"),
            (["explore", "--persona", "accountant", "--mission", "MIS-ACC-007"], "QA-072"),
            (["triage", "--run", "P3-7c21e0a94b1f-a1"], "QA-101"),
            (["report", "--run", "P3-7c21e0a94b1f-a1", "--dry-run"], "QA-104"),
            (["outbox", "replay"], "QA-093"),
            (["ledger", "sync"], "QA-105"),
        ],
    )
    def test_a_command_not_built_yet_names_its_ticket_and_fails(self, arguments: List[str], ticket: str) -> None:
        outcome = CliRunner().invoke(app, arguments)
        assert outcome.exit_code == 1
        assert f"ticket {ticket}" in outcome.output

    def test_validate_passes_on_the_qa_root(self, qa_root: Path) -> None:
        outcome = CliRunner().invoke(app, ["validate", "--root", str(qa_root)])
        assert outcome.exit_code == 0, outcome.output
        assert "qa validate: every check passed." in outcome.output

    def test_validate_fails_and_prints_each_problem(self, tmp_qa_root: Path) -> None:
        (tmp_qa_root / "CLAUDE.md").write_text("# Not the appendix\n", encoding="utf-8")
        outcome = CliRunner().invoke(app, ["validate", "--root", str(tmp_qa_root), "--node", "no-such-node-binary"])
        assert outcome.exit_code == 1
        assert "CLAUDE.md:line 1: Differs from Appendix A" in outcome.output
        assert "tools/mermaid/parse.mjs:line 1: Node is not installed" in outcome.output
        assert "problem(s) found" in outcome.output
