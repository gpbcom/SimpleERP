from __future__ import annotations

from datetime import UTC, datetime
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.records.request.vote.enums import VoteState
from erp_models.records.request.vote.exceptions import (
    SEInvalidRequestVoteException,
    SERequestVoteInvalidCompany,
    SERequestVoteInvalidRequest,
    SERequestVoteInvalidState,
    SERequestVoteInvalidVotedAt,
)
from erp_models.records.request.vote.vote import RequestVote


class TestRequestVote:
    VOTED_AT = datetime(2026, 12, 6, 9, 30, tzinfo=UTC)

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"request": 17, "company": "acme", "voted_at": "2026-12-06T09:30:00+00:00"}

    def test_defaults(self) -> None:
        vote = RequestVote.model_validate(self.valid_fields())
        assert vote.request == 17
        assert vote.company == "acme"
        assert vote.voted_at == self.VOTED_AT
        assert vote.state is VoteState.COUNTED

    def test_the_request_bound_is_one(self) -> None:
        assert RequestVote.REQUEST_MIN == 1

    def test_full_valid_construction(self) -> None:
        vote = RequestVote(request=204, company="acme", voted_at=self.VOTED_AT, state=VoteState.WITHDRAWN)
        assert vote.request == 204
        assert vote.state is VoteState.WITHDRAWN

    def test_none_becomes_the_default(self) -> None:
        fields = self.valid_fields()
        fields["state"] = None
        assert RequestVote.model_validate(fields).state is VoteState.COUNTED

    def test_a_company_is_stripped(self) -> None:
        fields = self.valid_fields()
        fields["company"] = "  acme "
        assert RequestVote.model_validate(fields).company == "acme"

    def test_a_state_value_is_accepted(self) -> None:
        fields = self.valid_fields()
        fields["state"] = "withdrawn"
        assert RequestVote.model_validate(fields).state is VoteState.WITHDRAWN

    @pytest.mark.parametrize("field", ["request", "company", "voted_at"])
    def test_a_missing_required_field_is_refused(self, field: str) -> None:
        fields = self.valid_fields()
        del fields[field]
        with pytest.raises(ValidationError):
            RequestVote.model_validate(fields)

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("request", None, SERequestVoteInvalidRequest),
            ("request", 0, SERequestVoteInvalidRequest),
            ("request", -1, SERequestVoteInvalidRequest),
            ("request", True, SERequestVoteInvalidRequest),
            ("request", "17", SERequestVoteInvalidRequest),
            ("request", 1.5, SERequestVoteInvalidRequest),
            ("company", None, SERequestVoteInvalidCompany),
            ("company", "", SERequestVoteInvalidCompany),
            ("company", "   ", SERequestVoteInvalidCompany),
            ("company", 5, SERequestVoteInvalidCompany),
            ("voted_at", None, SERequestVoteInvalidVotedAt),
            ("voted_at", "", SERequestVoteInvalidVotedAt),
            ("voted_at", "yesterday", SERequestVoteInvalidVotedAt),
            ("voted_at", "2026-12-06T09:30:00", SERequestVoteInvalidVotedAt),
            ("voted_at", 5, SERequestVoteInvalidVotedAt),
            ("voted_at", True, SERequestVoteInvalidVotedAt),
            ("state", "removed", SERequestVoteInvalidState),
            ("state", "", SERequestVoteInvalidState),
            ("state", 3, SERequestVoteInvalidState),
            ("state", True, SERequestVoteInvalidState),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            RequestVote.model_validate(fields)

    def test_a_naive_datetime_is_refused(self) -> None:
        with pytest.raises(SERequestVoteInvalidVotedAt):
            RequestVote(request=1, company="acme", voted_at=datetime(2026, 12, 6, 9, 30))

    @pytest.mark.parametrize(
        "error",
        [
            SERequestVoteInvalidCompany,
            SERequestVoteInvalidRequest,
            SERequestVoteInvalidState,
            SERequestVoteInvalidVotedAt,
        ],
    )
    def test_every_field_exception_shares_the_model_base(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidRequestVoteException)

    def test_the_model_base_is_not_a_value_error(self) -> None:
        assert not issubclass(SEInvalidRequestVoteException, ValueError)

    def test_the_model_is_frozen(self) -> None:
        vote = RequestVote.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            vote.state = VoteState.WITHDRAWN

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["internal_note"] = "hidden"
        with pytest.raises(ValidationError):
            RequestVote.model_validate(fields)

    def test_round_trip(self) -> None:
        vote = RequestVote(request=9, company="acme", voted_at=self.VOTED_AT, state=VoteState.WITHDRAWN)
        dumped = vote.model_dump(mode="json")
        assert dumped["state"] == "withdrawn"
        assert dumped["company"] == "acme"
        assert RequestVote.model_validate(dumped) == vote
