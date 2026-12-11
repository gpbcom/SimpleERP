from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.records.request.vote.exceptions import (
    SEInvalidRequestVoteTallyException,
    SERequestVoteTallyInvalidRequest,
    SERequestVoteTallyInvalidVoted,
    SERequestVoteTallyInvalidVotes,
)
from erp_models.records.request.vote.tally import RequestVoteTally


class TestRequestVoteTally:
    """The tests of ``RequestVoteTally``."""

    def test_defaults(self) -> None:
        """Check that a tally of a request has no votes and has not voted by default."""
        tally = RequestVoteTally(request=17)
        assert tally.request == 17
        assert tally.votes == 0
        assert tally.voted is False

    def test_full_valid_construction(self) -> None:
        """Check that every field is kept when all of them are given valid values."""
        tally = RequestVoteTally(request=204, votes=31, voted=True)
        assert tally.request == 204
        assert tally.votes == 31
        assert tally.voted is True

    @pytest.mark.parametrize(("name", "default"), [("votes", 0), ("voted", False)])
    def test_none_becomes_the_default(self, name: str, default: JsonValue) -> None:
        """Check that giving ``None`` for the votes or for the voted flag gives its default.

        Args:
            name (str): The name of the field.
            default (JsonValue): The default expected.
        """
        values: Dict[str, JsonValue] = {"request": 1, name: None}
        assert getattr(RequestVoteTally.model_validate(values), name) == default

    def test_a_missing_request_is_refused(self) -> None:
        """Check that a tally without a request is refused."""
        with pytest.raises(ValidationError):
            RequestVoteTally.model_validate({"votes": 3})

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("request", None, SERequestVoteTallyInvalidRequest),
            ("request", 0, SERequestVoteTallyInvalidRequest),
            ("request", -1, SERequestVoteTallyInvalidRequest),
            ("request", True, SERequestVoteTallyInvalidRequest),
            ("request", "17", SERequestVoteTallyInvalidRequest),
            ("request", 1.5, SERequestVoteTallyInvalidRequest),
            ("votes", -1, SERequestVoteTallyInvalidVotes),
            ("votes", True, SERequestVoteTallyInvalidVotes),
            ("votes", "3", SERequestVoteTallyInvalidVotes),
            ("votes", 1.5, SERequestVoteTallyInvalidVotes),
            ("voted", "yes", SERequestVoteTallyInvalidVoted),
            ("voted", 1, SERequestVoteTallyInvalidVoted),
            ("voted", [True], SERequestVoteTallyInvalidVoted),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        """Check that a bad value raises the exception of its field, which belongs to the family of the model.

        Args:
            name (str): The name of the field.
            value (JsonValue): The bad value.
            error (Type[Exception]): The exception expected.
        """
        values: Dict[str, JsonValue] = {"request": 1, name: value}
        with pytest.raises(error) as raised:
            RequestVoteTally.model_validate(values)
        assert isinstance(raised.value, SEInvalidRequestVoteTallyException)

    @pytest.mark.parametrize(
        "error",
        [SERequestVoteTallyInvalidRequest, SERequestVoteTallyInvalidVoted, SERequestVoteTallyInvalidVotes],
    )
    def test_every_field_exception_shares_the_model_base(self, error: Type[Exception]) -> None:
        """Check that each field exception is a subclass of the model base exception.

        Args:
            error (Type[Exception]): The exception expected.
        """
        assert issubclass(error, SEInvalidRequestVoteTallyException)

    def test_the_model_is_frozen(self) -> None:
        """Check that assigning the votes of the frozen model raises a validation error."""
        tally = RequestVoteTally(request=1)
        with pytest.raises(ValidationError):
            tally.votes = 3  # type: ignore[misc]

    def test_rejects_unknown_keys(self) -> None:
        """Check that an unknown key is refused."""
        with pytest.raises(ValidationError):
            RequestVoteTally.model_validate({"request": 1, "unknown": 1})

    def test_round_trip(self) -> None:
        """Check that the tally is rebuilt equal from its dictionary and from its JSON."""
        tally = RequestVoteTally(request=9, votes=4, voted=True)
        assert RequestVoteTally.model_validate(tally.model_dump()) == tally
        assert RequestVoteTally.model_validate_json(tally.model_dump_json()) == tally
