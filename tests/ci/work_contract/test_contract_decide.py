from __future__ import annotations

from pathlib import Path
from typing import List

import pytest

from tests.ci.work_contract.helpers import (
    LABEL,
    SHA,
    a_contract,
    a_gap_contract,
    a_world,
    an_overlapping_contract,
    contract_comment,
    contracts_posted,
    decide,
    digest_of,
    first_flag,
    posted,
    status_writes,
)


class TestContractDecide:
    def test_a_clean_approval_posts_the_approved_contract_and_one_status(self, tmp_path: Path) -> None:
        world = a_world(comments=[contract_comment(a_contract())])
        result = decide(tmp_path, world, "alice", "/contract approve 1")
        assert result.returncode == 0, result.stderr
        approved = contracts_posted(tmp_path)[-1]
        assert approved["state"] == "Approved"
        writes = status_writes(tmp_path)
        assert len(writes) == 1
        assert writes[0]["sha"] == SHA
        assert writes[0]["context"] == "work-contract/#7"
        assert writes[0]["state"] == "success"
        assert "v1" in writes[0]["description"]
        assert digest_of(approved)[:12] in writes[0]["description"]

    @pytest.mark.parametrize(
        ("actor", "role"),
        [("bob", "write"), ("dependabot[bot]", "admin"), ("github-actions[bot]", "admin")],
        ids=["not a maintainer", "a bot", "the workflow's own bot"],
    )
    def test_a_non_maintainer_or_a_bot_is_refused_and_audited(self, tmp_path: Path, actor: str, role: str) -> None:
        world = a_world(comments=[contract_comment(a_contract())], permissions={actor: role})
        result = decide(tmp_path, world, actor, "/contract approve 1")
        assert result.returncode == 1
        assert status_writes(tmp_path) == []
        assert any(actor in body for body in posted(tmp_path))
        assert all(contract["state"] != "Approved" for contract in contracts_posted(tmp_path))

    def test_an_overlap_is_refused_with_the_file_and_both_roles(self, tmp_path: Path) -> None:
        world = a_world(comments=[contract_comment(an_overlapping_contract())])
        result = decide(tmp_path, world, "alice", "/contract approve 1")
        assert result.returncode == 1
        assert status_writes(tmp_path) == []
        body = "\n".join(posted(tmp_path))
        assert "src/x.py" in body
        assert "Backend Engineer" in body
        assert "Test Engineer" in body

    @pytest.mark.parametrize(
        ("labels", "status"), [([LABEL], "Ready"), ([], "Backlog")], ids=["label back", "Ready lost"]
    )
    def test_the_label_back_or_a_lost_ready_status_stops_the_run(
        self, tmp_path: Path, labels: List[str], status: str
    ) -> None:
        world = a_world(comments=[contract_comment(a_contract())], labels=labels, status=status)
        result = decide(tmp_path, world, "alice", "/contract approve 1")
        assert result.returncode == 3
        assert status_writes(tmp_path) == []

    def test_a_version_that_is_not_the_contracts_is_refused(self, tmp_path: Path) -> None:
        world = a_world(comments=[contract_comment(a_contract())])
        result = decide(tmp_path, world, "alice", "/contract approve 2")
        assert result.returncode == 1
        assert status_writes(tmp_path) == []

    def test_a_marker_of_another_author_is_not_a_contract(self, tmp_path: Path) -> None:
        world = a_world(comments=[contract_comment(a_contract(), author="mallory")])
        result = decide(tmp_path, world, "alice", "/contract approve 1")
        assert result.returncode == 1
        assert status_writes(tmp_path) == []

    def test_a_forged_marker_after_the_real_one_is_ignored(self, tmp_path: Path) -> None:
        comments = [
            contract_comment(an_overlapping_contract(), created="2026-01-01T10:00:00Z"),
            contract_comment(a_contract(), author="mallory", created="2026-01-01T11:00:00Z"),
        ]
        result = decide(tmp_path, a_world(comments=comments), "alice", "/contract approve 1")
        assert result.returncode == 1
        assert status_writes(tmp_path) == []

    def test_a_revision_returns_the_contract_to_draft(self, tmp_path: Path) -> None:
        world = a_world(comments=[contract_comment(a_contract())])
        result = decide(tmp_path, world, "alice", "/contract revise split the second task")
        assert result.returncode == 0, result.stderr
        assert contracts_posted(tmp_path)[-1]["state"] == "Draft"
        assert status_writes(tmp_path) == []

    def test_a_refusal_closes_the_contract_as_refused(self, tmp_path: Path) -> None:
        world = a_world(comments=[contract_comment(a_contract())])
        result = decide(tmp_path, world, "alice", "/contract refuse out of scope")
        assert result.returncode == 0, result.stderr
        assert contracts_posted(tmp_path)[-1]["state"] == "Refused"
        assert status_writes(tmp_path) == []

    def test_a_gap_is_accepted_with_a_reason(self, tmp_path: Path) -> None:
        world = a_world(comments=[contract_comment(a_gap_contract())])
        result = decide(tmp_path, world, "alice", "/contract accept-gap docs/y.md generated by the build")
        assert result.returncode == 0, result.stderr
        accepted = first_flag(contracts_posted(tmp_path)[-1])["accepted"]
        assert isinstance(accepted, dict)
        assert accepted["by"] == "alice"
        assert accepted["reason"] == "generated by the build"
        assert status_writes(tmp_path) == []

    def test_an_overlap_can_never_be_accepted(self, tmp_path: Path) -> None:
        world = a_world(comments=[contract_comment(an_overlapping_contract())])
        result = decide(tmp_path, world, "alice", "/contract accept-gap src/x.py we know")
        assert result.returncode == 1
        assert status_writes(tmp_path) == []
