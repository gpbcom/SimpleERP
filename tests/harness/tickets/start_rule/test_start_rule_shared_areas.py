from __future__ import annotations

# Standard library imports
from typing import List, Set

# Third-party imports
import pytest

# First-party imports
from erp_harness.tickets.start.start_rule import StartRule


class TestStartRuleSharedAreas:
    """Tests of the areas two tickets share: the same one, or one below the other (TKT-16)."""

    @pytest.mark.parametrize(
        ("mine", "theirs", "expected"),
        [
            ({"backend/shared/context"}, {"backend/shared/logging"}, []),
            ({"backend/shared"}, {"backend/shared/context"}, ["backend/shared/context"]),
            ({"backend/shared/context"}, {"backend/shared"}, ["backend/shared/context"]),
            ({"backend/ai"}, {"backend/aim"}, []),
            ({"docs"}, {"docs"}, ["docs"]),
            ({"*"}, {"docs"}, ["*", "docs"]),
        ],
    )
    def test_two_areas_overlap_when_one_is_the_other_or_a_folder_below_it(
        self, mine: Set[str], theirs: Set[str], expected: List[str]
    ) -> None:
        """Check that a folder locks the folders below it, and no other.

        Args:
            mine (Set[str]): The areas of the ticket that would start.
            theirs (Set[str]): The areas of the open ticket.
            expected (List[str]): The areas they share.
        """
        assert StartRule().shared_areas(mine, theirs) == expected
