from __future__ import annotations

from typing import Dict

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.schema.requests.request.vote.ballot import VoteBallot
from erp_models.schema.requests.request.vote.exceptions import (
    SEInvalidVoteBallotException,
    SEVoteBallotInvalidRequestId,
)


class TestVoteBallot:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"request_id": 41}

    def test_defaults(self) -> None:
        assert VoteBallot.REQUEST_ID_MIN == 1
        assert VoteBallot.model_fields["request_id"].is_required()

    def test_full_valid_construction(self) -> None:
        assert VoteBallot.model_validate(self.valid_fields()).model_dump() == self.valid_fields()

    def test_none_is_refused_as_there_is_no_default(self) -> None:
        with pytest.raises(SEVoteBallotInvalidRequestId):
            VoteBallot.model_validate({"request_id": None})

    @pytest.mark.parametrize("value", [True, "41", 0, -1, None])
    def test_rejects_bad_values(self, value: JsonValue) -> None:
        with pytest.raises(SEVoteBallotInvalidRequestId):
            VoteBallot.model_validate({"request_id": value})

    def test_a_missing_request_id_is_refused(self) -> None:
        with pytest.raises(ValidationError):
            VoteBallot.model_validate({})

    def test_the_field_error_shares_the_base_exception(self) -> None:
        assert issubclass(SEVoteBallotInvalidRequestId, SEInvalidVoteBallotException)
        assert issubclass(SEInvalidVoteBallotException, Exception)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            VoteBallot.model_validate({"request_id": 41, "person": "jane"})

    def test_the_model_is_frozen(self) -> None:
        built = VoteBallot.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            built.request_id = 42

    def test_round_trip(self) -> None:
        built = VoteBallot.model_validate(self.valid_fields())
        assert VoteBallot.model_validate(built.model_dump()) == built
        assert VoteBallot.model_validate_json(built.model_dump_json()) == built
