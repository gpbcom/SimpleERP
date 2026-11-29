from __future__ import annotations

from typing import Dict

import pytest

from erp_devops.models.reach.reach import Reach
from erp_devops.service.priority.triage_prioritiser import TriagePrioritiser


class TestTriagePrioritiser:
    @pytest.fixture
    def prioritiser(self) -> TriagePrioritiser:
        return TriagePrioritiser()

    def test_forty_companies_come_before_three_companies_with_many_votes(self, prioritiser: TriagePrioritiser) -> None:
        reaches = {1: Reach(companies=3, users=500, votes=900), 2: Reach(companies=40, users=1, votes=0)}

        assert prioritiser.rank(reaches) == {2: 1, 1: 2}

    def test_users_break_a_companies_tie(self, prioritiser: TriagePrioritiser) -> None:
        reaches = {1: Reach(companies=5, users=10, votes=99), 2: Reach(companies=5, users=20, votes=0)}

        assert prioritiser.rank(reaches) == {2: 1, 1: 2}

    def test_votes_break_a_users_tie(self, prioritiser: TriagePrioritiser) -> None:
        reaches = {1: Reach(companies=5, users=10, votes=1), 2: Reach(companies=5, users=10, votes=7)}

        assert prioritiser.rank(reaches) == {2: 1, 1: 2}

    def test_the_lowest_ticket_number_breaks_a_full_tie(self, prioritiser: TriagePrioritiser) -> None:
        reaches = {9: Reach(companies=2, users=3, votes=4), 4: Reach(companies=2, users=3, votes=4)}

        assert prioritiser.rank(reaches) == {4: 1, 9: 2}

    def test_a_single_ticket_is_priority_one(self, prioritiser: TriagePrioritiser) -> None:
        assert prioritiser.rank({12: Reach(companies=1, users=1, votes=1)}) == {12: 1}

    def test_an_empty_mapping_gives_an_empty_mapping(self, prioritiser: TriagePrioritiser) -> None:
        assert prioritiser.rank({}) == {}

    def test_ranks_are_distinct_from_one_to_the_number_of_tickets(self, prioritiser: TriagePrioritiser) -> None:
        reaches: Dict[int, Reach] = {number: Reach(companies=number % 3) for number in range(1, 8)}

        assert sorted(prioritiser.rank(reaches).values()) == list(range(1, 8))

    def test_the_same_input_gives_the_same_output(self, prioritiser: TriagePrioritiser) -> None:
        reaches = {1: Reach(companies=2), 2: Reach(companies=40), 3: Reach(companies=2, votes=5)}

        assert prioritiser.rank(reaches) == prioritiser.rank(reaches) == {2: 1, 3: 2, 1: 3}
