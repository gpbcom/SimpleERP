from __future__ import annotations

# Standard library imports
from pathlib import Path

# Third-party imports
import pytest

# First-party imports
from erp_harness.tickets.start.ticket_plans import TicketPlans
from tests.harness.tickets.helpers import APPROVED, AWAITING, NEXT, make_repo, write_plan

PUSH_AWAITING = "**Push:** 🟡 Awaiting code review"


class TestPlanStateStatusLine:
    """Tests of the state of a plan, read from its status lines only (TKT-3)."""

    @pytest.mark.parametrize(
        ("status", "body", "expected"),
        [
            (AWAITING, f"- K05 refuses an Edit that adds `{APPROVED}` to a PLAN.md.\n", "planned"),
            (AWAITING, f'```json\n{{"brief": "writes {APPROVED} when the person approves"}}\n```\n', "planned"),
            (AWAITING, f"```text\n{APPROVED}\n```\n", "planned"),
            (APPROVED, "", "approved"),
            (APPROVED, f"- The run writes `{PUSH_AWAITING}` when it stops (TKT-18).\n", "approved"),
            (f"{APPROVED}\n{PUSH_AWAITING}", "", "code_review"),
        ],
    )
    def test_only_the_status_lines_tell_the_state_of_a_plan(
        self, tmp_path: Path, status: str, body: str, expected: str
    ) -> None:
        """Check that a plan quoting an approval or a push line in its tasks keeps the state of its status lines.

        Args:
            tmp_path (Path): Pytest's temporary folder.
            status (str): The status lines of the plan.
            body (str): The text of the plan that quotes one.
            expected (str): The state of the plan.
        """
        main = make_repo(tmp_path)
        plan = write_plan(main, NEXT, status)
        plan.write_text(plan.read_text(encoding="utf-8") + body, encoding="utf-8")
        assert TicketPlans().plan_state(main, NEXT) == expected

    def test_a_folder_without_a_plan_has_none(self, tmp_path: Path) -> None:
        """Check that a ticket with no ``PLAN.md`` has no plan.

        Args:
            tmp_path (Path): Pytest's temporary folder.
        """
        assert TicketPlans().plan_state(make_repo(tmp_path), NEXT) == "no_plan"
