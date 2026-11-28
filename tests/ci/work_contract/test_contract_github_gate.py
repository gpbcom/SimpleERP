from __future__ import annotations

from pathlib import Path
from typing import List, Optional

import pytest

from tests.ci.work_contract.helpers import (
    LABEL,
    REPO,
    a_contract,
    a_status,
    a_world,
    an_approved_contract,
    contract_comment,
    decide,
    digest_of,
    gate,
    run_script,
    world_after,
)


class TestContractGate:
    def test_an_approved_contract_with_its_status_lets_the_workers_start(self, tmp_path: Path) -> None:
        approved = an_approved_contract()
        world = a_world(comments=[contract_comment(approved)], statuses=[a_status(approved)])
        result = gate(tmp_path, world)
        assert result.returncode == 0, result.stderr

    def test_an_approval_decided_through_the_script_passes_the_gate(self, tmp_path: Path) -> None:
        world = a_world(comments=[contract_comment(a_contract())])
        assert decide(tmp_path, world, "alice", "/contract approve 1").returncode == 0
        result = run_script(tmp_path, world_after(tmp_path), "gate", "--repo", REPO, "--issue", "7")
        assert result.returncode == 0, result.stderr

    def test_a_proposed_contract_is_refused(self, tmp_path: Path) -> None:
        proposed = a_contract()
        world = a_world(comments=[contract_comment(proposed)], statuses=[a_status(proposed)])
        assert gate(tmp_path, world).returncode == 1

    def test_a_newer_draft_version_is_refused(self, tmp_path: Path) -> None:
        approved = an_approved_contract()
        comments = [
            contract_comment(approved, created="2026-01-02T10:00:00Z"),
            contract_comment(a_contract("Draft", version=2), created="2026-01-03T10:00:00Z"),
        ]
        world = a_world(comments=comments, statuses=[a_status(approved)])
        assert gate(tmp_path, world).returncode == 1

    def test_a_missing_status_is_refused(self, tmp_path: Path) -> None:
        world = a_world(comments=[contract_comment(an_approved_contract())])
        assert gate(tmp_path, world).returncode == 1

    def test_a_status_created_by_another_login_is_refused(self, tmp_path: Path) -> None:
        approved = an_approved_contract()
        world = a_world(comments=[contract_comment(approved)], statuses=[a_status(approved, creator="mallory")])
        assert gate(tmp_path, world).returncode == 1

    def test_a_status_of_another_context_is_refused(self, tmp_path: Path) -> None:
        approved = an_approved_contract()
        world = a_world(
            comments=[contract_comment(approved)], statuses=[a_status(approved, context="work-contract/#8")]
        )
        assert gate(tmp_path, world).returncode == 1

    @pytest.mark.parametrize(
        "version_and_digest",
        ["v2 {digest}", "v1 000000000000"],
        ids=["another version", "another digest"],
    )
    def test_a_status_of_another_version_or_digest_is_refused(self, tmp_path: Path, version_and_digest: str) -> None:
        approved = an_approved_contract()
        text = version_and_digest.format(digest=digest_of(approved)[:12]) + " approved by alice"
        status = a_status(approved, description=text)
        world = a_world(comments=[contract_comment(approved)], statuses=[status])
        assert gate(tmp_path, world).returncode == 1

    def test_a_contract_edited_by_hand_after_approval_is_refused(self, tmp_path: Path) -> None:
        approved = an_approved_contract()
        status = a_status(approved)
        approved["required_checks"] = ["pytest", "nothing"]
        world = a_world(comments=[contract_comment(approved)], statuses=[status])
        assert gate(tmp_path, world).returncode == 1

    @pytest.mark.parametrize(
        ("labels", "status"),
        [([LABEL], "Ready"), ([], "Backlog"), ([], None)],
        ids=["label back", "status not Ready", "status missing"],
    )
    def test_the_label_or_a_status_other_than_ready_is_refused(
        self, tmp_path: Path, labels: List[str], status: Optional[str]
    ) -> None:
        approved = an_approved_contract()
        world = a_world(
            comments=[contract_comment(approved)], statuses=[a_status(approved)], labels=labels, status=status
        )
        assert gate(tmp_path, world).returncode == 1

    def test_a_forged_marker_by_another_author_is_ignored(self, tmp_path: Path) -> None:
        approved = an_approved_contract()
        comments = [
            contract_comment(approved, created="2026-01-02T10:00:00Z"),
            contract_comment(a_contract("Draft", version=2), author="mallory", created="2026-01-03T10:00:00Z"),
        ]
        world = a_world(comments=comments, statuses=[a_status(approved)])
        assert gate(tmp_path, world).returncode == 0

    def test_an_approved_marker_by_another_author_alone_is_no_contract(self, tmp_path: Path) -> None:
        approved = an_approved_contract()
        world = a_world(comments=[contract_comment(approved, author="mallory")], statuses=[a_status(approved)])
        assert gate(tmp_path, world).returncode == 1
