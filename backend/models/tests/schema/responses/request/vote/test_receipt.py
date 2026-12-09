from __future__ import annotations

from datetime import UTC, datetime
from typing import Dict

import pytest
from pydantic import BaseModel, JsonValue, ValidationError

from erp_models.records.request.vote.enums import VoteState
from erp_models.records.request.vote.vote import RequestVote
from erp_models.schema.responses.request.vote.exceptions import (
    SERequestVoteReceiptInvalidRequestId,
    SERequestVoteReceiptInvalidState,
    SERequestVoteReceiptInvalidVotedAt,
)
from erp_models.schema.responses.request.vote.receipt import RequestVoteReceipt


class TestRequestVoteReceipt:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"request_id": 7, "state": "counted", "voted_at": "2026-12-01T10:00:00+00:00"}

    def test_a_vote_receipt_is_a_pydantic_model(self) -> None:
        assert issubclass(RequestVoteReceipt, BaseModel)

    def test_defaults(self) -> None:
        assert RequestVoteReceipt.REQUEST_ID_MIN == 1
        assert all(field.is_required() for field in RequestVoteReceipt.model_fields.values())

    def test_full_valid_construction(self) -> None:
        built = RequestVoteReceipt.model_validate(self.valid_fields())
        assert built.request_id == 7
        assert built.state is VoteState.COUNTED
        assert built.voted_at == datetime(2026, 12, 1, 10, tzinfo=UTC)

    @pytest.mark.parametrize(
        ("name", "error"),
        [
            ("request_id", SERequestVoteReceiptInvalidRequestId),
            ("state", SERequestVoteReceiptInvalidState),
            ("voted_at", SERequestVoteReceiptInvalidVotedAt),
        ],
    )
    def test_none_becomes_the_default(self, name: str, error: type) -> None:
        values = self.valid_fields()
        values[name] = None
        with pytest.raises(error):
            RequestVoteReceipt.model_validate(values)

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("request_id", 0, SERequestVoteReceiptInvalidRequestId),
            ("request_id", True, SERequestVoteReceiptInvalidRequestId),
            ("request_id", "7", SERequestVoteReceiptInvalidRequestId),
            ("state", "pending", SERequestVoteReceiptInvalidState),
            ("state", 5, SERequestVoteReceiptInvalidState),
            ("voted_at", "yesterday", SERequestVoteReceiptInvalidVotedAt),
            ("voted_at", 5, SERequestVoteReceiptInvalidVotedAt),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: type) -> None:
        values = self.valid_fields()
        values[name] = value
        with pytest.raises(error):
            RequestVoteReceipt.model_validate(values)

    def test_rejects_unknown_keys(self) -> None:
        values = self.valid_fields()
        values["extra"] = "x"
        with pytest.raises(ValidationError):
            RequestVoteReceipt.model_validate(values)

    def test_round_trip(self) -> None:
        built = RequestVoteReceipt.model_validate(self.valid_fields())
        assert RequestVoteReceipt.model_validate(built.model_dump()) == built
        assert RequestVoteReceipt.model_validate(built.model_dump(mode="json")) == built
        assert RequestVoteReceipt.model_validate_json(built.model_dump_json()) == built

    def test_from_vote_copies_the_fields_of_a_vote(self) -> None:
        vote = RequestVote(
            request=7,
            company="acme",
            voted_at=datetime(2026, 12, 1, 10, tzinfo=UTC),
            state=VoteState.WITHDRAWN,
        )
        built = RequestVoteReceipt.from_vote(vote)
        assert built.request_id == 7
        assert built.state is VoteState.WITHDRAWN
        assert built.voted_at == vote.voted_at
