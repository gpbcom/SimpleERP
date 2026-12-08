from __future__ import annotations

from datetime import UTC, datetime
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.schema.responses.request.public_request.exceptions import (
    SEInvalidPublicRequestException,
    SEPublicRequestInvalidDeclinedAt,
    SEPublicRequestInvalidReason,
    SEPublicRequestInvalidRequest,
    SEPublicRequestInvalidTitle,
    SEPublicRequestInvalidVoted,
    SEPublicRequestInvalidVotes,
)
from erp_models.schema.responses.request.public_request.public_request import PublicRequest


class TestPublicRequest:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "request": 12,
            "title": "Add a dark mode",
            "reason": "Out of scope.",
            "votes": 4,
            "voted": True,
            "declined_at": "2026-12-01T09:30:00+00:00",
        }

    def minimal_fields(self) -> Dict[str, JsonValue]:
        return {"request": 12, "reason": "Out of scope.", "votes": 0, "declined_at": "2026-12-01T09:30:00+00:00"}

    def test_defaults(self) -> None:
        built = PublicRequest.model_validate(self.minimal_fields())
        assert built.title is None
        assert built.voted is False
        assert built.votes == 0
        assert PublicRequest.REQUEST_MIN == 1
        assert PublicRequest.VOTES_MIN == 0

    def test_full_valid_construction(self) -> None:
        built = PublicRequest.model_validate(self.valid_fields())
        assert built.request == 12
        assert built.title == "Add a dark mode"
        assert built.reason == "Out of scope."
        assert built.votes == 4
        assert built.voted is True
        assert built.declined_at == datetime(2026, 12, 1, 9, 30, tzinfo=UTC)

    @pytest.mark.parametrize(("name", "default"), [("title", None), ("voted", False)])
    def test_none_becomes_the_default(self, name: str, default: JsonValue) -> None:
        fields = self.valid_fields()
        fields[name] = None
        assert getattr(PublicRequest.model_validate(fields), name) == default

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("request", 0, SEPublicRequestInvalidRequest),
            ("request", True, SEPublicRequestInvalidRequest),
            ("request", "12", SEPublicRequestInvalidRequest),
            ("request", None, SEPublicRequestInvalidRequest),
            ("title", "", SEPublicRequestInvalidTitle),
            ("title", " ", SEPublicRequestInvalidTitle),
            ("title", 5, SEPublicRequestInvalidTitle),
            ("reason", "", SEPublicRequestInvalidReason),
            ("reason", "  ", SEPublicRequestInvalidReason),
            ("reason", 5, SEPublicRequestInvalidReason),
            ("reason", None, SEPublicRequestInvalidReason),
            ("votes", -1, SEPublicRequestInvalidVotes),
            ("votes", True, SEPublicRequestInvalidVotes),
            ("votes", "4", SEPublicRequestInvalidVotes),
            ("votes", None, SEPublicRequestInvalidVotes),
            ("voted", 1, SEPublicRequestInvalidVoted),
            ("voted", "true", SEPublicRequestInvalidVoted),
            ("declined_at", "2026-12-01T09:30:00", SEPublicRequestInvalidDeclinedAt),
            ("declined_at", "yesterday", SEPublicRequestInvalidDeclinedAt),
            ("declined_at", datetime(2026, 12, 1, 9, 30), SEPublicRequestInvalidDeclinedAt),
            ("declined_at", None, SEPublicRequestInvalidDeclinedAt),
            ("declined_at", 5, SEPublicRequestInvalidDeclinedAt),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[name] = value
        with pytest.raises(error):
            PublicRequest.model_validate(fields)

    @pytest.mark.parametrize("name", ["request", "reason", "votes", "declined_at"])
    def test_a_missing_field_is_refused(self, name: str) -> None:
        fields = self.valid_fields()
        del fields[name]
        with pytest.raises(ValidationError):
            PublicRequest.model_validate(fields)

    def test_every_field_error_shares_the_base_exception(self) -> None:
        assert issubclass(SEPublicRequestInvalidVotes, SEInvalidPublicRequestException)
        assert issubclass(SEInvalidPublicRequestException, Exception)

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["priority"] = "high"
        with pytest.raises(ValidationError):
            PublicRequest.model_validate(fields)

    @pytest.mark.parametrize("name", ["company", "reporter", "companies"])
    def test_it_has_no_company_or_person_field(self, name: str) -> None:
        assert name not in PublicRequest.model_fields

    @pytest.mark.parametrize("name", ["company", "reporter", "companies"])
    def test_a_company_or_person_key_is_refused_as_unknown(self, name: str) -> None:
        fields = self.valid_fields()
        fields[name] = "acme"
        with pytest.raises(ValidationError):
            PublicRequest.model_validate(fields)

    def test_the_model_is_frozen(self) -> None:
        built = PublicRequest.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            built.votes = 5

    def test_round_trip(self) -> None:
        built = PublicRequest.model_validate(self.valid_fields())
        assert PublicRequest.model_validate(built.model_dump()) == built
        assert PublicRequest.model_validate_json(built.model_dump_json()) == built
