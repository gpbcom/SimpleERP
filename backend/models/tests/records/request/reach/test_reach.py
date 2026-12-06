from __future__ import annotations

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.records.request.reach.exceptions import (
    SEInvalidReachException,
    SEReachInvalidCompanies,
    SEReachInvalidUsers,
    SEReachInvalidVotes,
)
from erp_models.records.request.reach.reach import Reach


class TestReach:
    def test_defaults(self) -> None:
        reach = Reach()
        assert (reach.companies, reach.users, reach.votes) == (0, 0, 0)

    def test_the_bounds_are_zero(self) -> None:
        assert (Reach.COMPANIES_MIN, Reach.USERS_MIN, Reach.VOTES_MIN) == (0, 0, 0)

    def test_full_valid_construction(self) -> None:
        reach = Reach.model_validate({"companies": 40, "users": 250, "votes": 12})
        assert (reach.companies, reach.users, reach.votes) == (40, 250, 12)

    @pytest.mark.parametrize("name", ["companies", "users", "votes"])
    def test_none_becomes_the_default(self, name: str) -> None:
        reach = Reach.model_validate({name: None})
        assert getattr(reach, name) == 0

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("companies", -1, SEReachInvalidCompanies),
            ("companies", True, SEReachInvalidCompanies),
            ("companies", "40", SEReachInvalidCompanies),
            ("companies", 1.5, SEReachInvalidCompanies),
            ("companies", [40], SEReachInvalidCompanies),
            ("users", -1, SEReachInvalidUsers),
            ("users", False, SEReachInvalidUsers),
            ("users", "250", SEReachInvalidUsers),
            ("users", 2.0, SEReachInvalidUsers),
            ("users", {"n": 1}, SEReachInvalidUsers),
            ("votes", -1, SEReachInvalidVotes),
            ("votes", True, SEReachInvalidVotes),
            ("votes", "12", SEReachInvalidVotes),
            ("votes", 0.5, SEReachInvalidVotes),
            ("votes", [1], SEReachInvalidVotes),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: type[Exception]) -> None:
        with pytest.raises(error):
            Reach.model_validate({name: value})

    @pytest.mark.parametrize("error", [SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes])
    def test_every_error_belongs_to_the_model_exception_family(self, error: type[Exception]) -> None:
        assert issubclass(error, SEInvalidReachException)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            Reach.model_validate({"companies": 40, "extra": 1})

    def test_round_trip(self) -> None:
        reach = Reach(companies=40, users=250, votes=12)
        assert Reach.model_validate(reach.model_dump(mode="json")) == reach
        assert Reach.model_validate_json(reach.model_dump_json()) == reach

    def test_a_reach_cannot_be_changed(self) -> None:
        reach = Reach(companies=40)
        with pytest.raises(ValidationError):
            reach.companies = 41
