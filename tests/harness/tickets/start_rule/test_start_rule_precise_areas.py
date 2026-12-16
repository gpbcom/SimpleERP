from __future__ import annotations

# Standard library imports
from typing import Dict, List, Set

# Third-party imports
import pytest

# First-party imports
from erp_harness.models.json_types import JsonTypes
from erp_harness.reports.gantt.areas.area_resolver import AreaResolver
from erp_harness.tickets.start.start_rule import StartRule
from erp_harness.tickets.start.ticket_graph_file import TicketGraphFile

TICKETS: Dict[str, JsonTypes.Object] = {
    "T9.01": {"area": ".claude/workflows/ticket-run.js, .claude/scripts/erp_harness/team/, tests/harness/team/"},
    "T9.02": {"area": ".claude/scripts/erp_harness/checks/, tests/harness/checks/"},
    "T9.03": {"area": ".claude/workflows/, tests/harness/workflows/"},
    "T9.04": {"area": "backend/devops/src/erp_devops/service/roadmap/, frontend/devops/src/views/roadmap/"},
    "T9.05": {"area": "backend/devops/src/erp_devops/service/credit/, frontend/devops/src/views/credit/"},
    "T9.06": {"area": "backend/devops, frontend/devops"},
    "T9.07": {"area": "the Backoffice and the customers service"},
}


class TestStartRulePreciseAreas:
    """Tests of the areas a ticket's graph entry names as paths, locked no wider than they are written (TKT-16)."""

    @pytest.mark.parametrize(
        ("text", "expected"),
        [
            (
                ".claude/scripts/erp_harness/checks/, tests/harness/checks/",
                {".claude/scripts/erp_harness/checks", "tests/harness/checks"},
            ),
            (
                "`docs/specs/_templates/`, ./tests/conventions/specs/",
                {"docs/specs/_templates", "tests/conventions/specs"},
            ),
            ("backend/devops, frontend/devops", {"backend/devops", "frontend/devops"}),
            (".claude, tests/harness", {".claude", "tests/harness"}),
            ("backend/devops, AGENT.md", {"backend/devops"}),
            ("the harness, tests/harness", {"tests/harness"}),
        ],
    )
    def test_a_list_of_paths_is_kept_as_written(self, text: str, expected: Set[str]) -> None:
        """Check that a list of paths is kept as written, and that any other text gives its layout folders.

        Args:
            text (str): The areas as the graph writes them.
            expected (Set[str]): The areas locked.
        """
        assert AreaResolver().precise_areas(text, {}) == expected

    @pytest.mark.parametrize(
        ("mine", "theirs", "expected"),
        [
            ("T9.01", "T9.02", []),
            ("T9.01", "T9.03", [".claude/workflows/ticket-run.js"]),
            ("T9.04", "T9.05", []),
            (
                "T9.04",
                "T9.06",
                ["backend/devops/src/erp_devops/service/roadmap", "frontend/devops/src/views/roadmap"],
            ),
        ],
    )
    def test_two_tickets_share_an_area_only_where_their_paths_meet(
        self, mine: str, theirs: str, expected: List[str]
    ) -> None:
        """Check that two tickets of one service lock each other only where their paths meet.

        Args:
            mine (str): The ticket that would start.
            theirs (str): The open ticket.
            expected (List[str]): The areas they share.
        """
        graph = TicketGraphFile()
        rule = StartRule(graph_file=graph)
        assert rule.shared_areas(graph.area_of(TICKETS, mine), graph.area_of(TICKETS, theirs)) == expected

    def test_an_area_written_in_words_keeps_the_layout_folders(self) -> None:
        """Check that an area written in words is still read as the folders of the layout it names."""
        known = {"backoffice": "frontend/backoffice", "customers": "backend/customers"}
        assert AreaResolver().precise_areas(str(TICKETS["T9.07"]["area"]), known) == {
            "frontend/backoffice",
            "backend/customers",
        }
