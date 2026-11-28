from __future__ import annotations

import json
import subprocess
from pathlib import Path
from typing import List, Optional, Tuple

import pytest

from tests.ci.work_contract.helpers import (
    LABEL,
    REPO,
    SCRIPT,
    Contract,
    a_contract,
    a_world,
    contracts_posted,
    posted,
    run_script,
    status_writes,
)


class TestContractStart:
    def start(
        self, tmp_path: Path, world: Contract, actor: str = "alice"
    ) -> Tuple[subprocess.CompletedProcess[str], Path]:
        out = tmp_path / "ticket.json"
        args = ["start", "--repo", REPO, "--issue", "7", "--actor", actor, "--ticket-out", str(out)]
        return run_script(tmp_path, world, *args), out

    def test_a_ready_ticket_started_by_a_maintainer_is_written_out(self, tmp_path: Path) -> None:
        result, out = self.start(tmp_path, a_world(labels=["bug"]))
        assert result.returncode == 0, result.stderr
        ticket = json.loads(out.read_text(encoding="utf-8"))
        assert str(ticket["id"]) == "7"
        assert ticket["status"] == "Ready"
        assert ticket["title"] == "Add the export"
        assert ticket["body"] == "Export the ledger."
        assert "bug" in ticket["labels"]
        assert contracts_posted(tmp_path) == []

    @pytest.mark.parametrize(
        ("actor", "labels", "status"),
        [
            ("alice", [LABEL], "Ready"),
            ("bob", [], "Ready"),
            ("dependabot[bot]", [], "Ready"),
            ("alice", [], None),
            ("alice", [], "Backlog"),
        ],
        ids=["label on", "not a maintainer", "a bot", "status missing", "status not Ready"],
    )
    def test_a_refused_start_posts_one_reason_and_writes_nothing(
        self, tmp_path: Path, actor: str, labels: List[str], status: Optional[str]
    ) -> None:
        result, out = self.start(tmp_path, a_world(labels=labels, status=status), actor)
        assert result.returncode == 1
        assert not out.exists()
        comments = posted(tmp_path)
        assert len(comments) == 1
        assert comments[0].strip()
        assert "<!-- work-contract" not in comments[0]
        assert status_writes(tmp_path) == []

    def test_the_reason_of_a_label_refusal_names_the_label(self, tmp_path: Path) -> None:
        result, _ = self.start(tmp_path, a_world(labels=[LABEL]))
        assert result.returncode == 1
        assert LABEL in posted(tmp_path)[0]

    def test_a_contract_is_posted_with_its_marker(self, tmp_path: Path) -> None:
        contract = a_contract("Draft")
        path = tmp_path / "contract.json"
        path.write_text(json.dumps(contract), encoding="utf-8")
        result = run_script(tmp_path, a_world(), "post", "--repo", REPO, "--issue", "7", "--contract", str(path))
        assert result.returncode == 0, result.stderr
        assert contracts_posted(tmp_path) == [contract]
        assert status_writes(tmp_path) == []

    def test_an_unknown_command_is_a_usage_error(self, tmp_path: Path) -> None:
        result = run_script(tmp_path, a_world(), "bogus")
        assert SCRIPT.is_file()
        assert result.returncode == 2
