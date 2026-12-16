from __future__ import annotations

# Standard library imports
import json
from pathlib import Path

# Third-party imports
import pytest

# First-party imports
from tests.harness.tickets.file_lock.helpers import (
    DOCS,
    HELM,
    PACKS,
    TICKETS,
    make_file_lock_repo,
    write_plan_with_files,
)
from tests.harness.tickets.helpers import APPROVED, SHARED_BRANCH, git, lines, open_ticket, run

MANIFEST = "pyproject.toml"


class TestTicketsFileLockMergeable:
    """Tests of the file lock on the files two tickets may both change (TKT-16)."""

    @pytest.mark.parametrize(
        "shared",
        [MANIFEST, "uv.lock", "tests/contract/README.md", "tests/contract/.graphify/graph.svg"],
    )
    def test_a_ticket_that_shares_only_a_mergeable_file_may_start(self, tmp_path: Path, shared: str) -> None:
        """Check that a ticket starts beside an open one when their plans share only a mergeable file.

        Args:
            tmp_path (Path): Pytest's temporary folder.
            shared (str): The file both plans change.
        """
        main = make_file_lock_repo(tmp_path)
        write_plan_with_files(main, HELM, APPROVED, [shared])
        open_ticket(main, HELM)
        write_plan_with_files(main, PACKS, APPROVED, [shared])
        result = run(main, "check", "--ticket", PACKS)
        assert result.returncode == 0, result.stdout

    def test_next_starts_every_ticket_that_shares_only_mergeable_files(self, tmp_path: Path) -> None:
        """Check that ``next`` returns every ticket whose plans share only a manifest.

        Args:
            tmp_path (Path): Pytest's temporary folder.
        """
        main = make_file_lock_repo(tmp_path)
        for ticket in (HELM, PACKS, DOCS):
            write_plan_with_files(main, ticket, APPROVED, [MANIFEST])
        assert lines(run(main, "next", HELM, PACKS, DOCS)) == [HELM, PACKS, DOCS]

    def test_any_other_shared_file_still_holds_the_ticket_and_is_the_only_one_named(self, tmp_path: Path) -> None:
        """Check that a file that is not mergeable still holds the ticket, and that the mergeable one is not named.

        Args:
            tmp_path (Path): Pytest's temporary folder.
        """
        main = make_file_lock_repo(tmp_path)
        write_plan_with_files(main, HELM, APPROVED, [MANIFEST, "docs/technical/ci.md"])
        open_ticket(main, HELM)
        write_plan_with_files(main, PACKS, APPROVED, [MANIFEST, "docs/technical/ci.md"])
        result = run(main, "check", "--ticket", PACKS)
        assert lines(result) == [
            f"{HELM} is open in {main} and changes docs/technical/ci.md too: wait for it (file lock)."
        ]

    def test_a_ticket_whose_prerequisite_is_not_merged_still_waits(self, tmp_path: Path) -> None:
        """Check that a shared manifest holds a ticket whose prerequisite is not on ``develop`` yet.

        Args:
            tmp_path (Path): Pytest's temporary folder.
        """
        main = make_file_lock_repo(tmp_path)
        tickets = {**TICKETS, PACKS: {**TICKETS[PACKS], "deps": [DOCS]}}
        (tmp_path / "graph.json").write_text(json.dumps({"tickets": tickets}), encoding="utf-8")
        write_plan_with_files(main, DOCS, APPROVED, ["infra/terraform/main.tf"])
        git(main, "checkout", "-q", "-b", SHARED_BRANCH)
        git(main, "add", "-A")
        git(main, "commit", "-q", "-m", f"{DOCS}: finished, pull request open")
        write_plan_with_files(main, HELM, APPROVED, [MANIFEST])
        open_ticket(main, HELM)
        write_plan_with_files(main, PACKS, APPROVED, [MANIFEST])
        result = run(main, "check", "--ticket", PACKS)
        assert result.returncode == 1
        assert f"changes {MANIFEST}" in result.stdout
