from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.schema.requests.request.vote_casting.exceptions import (
    SEInvalidVoteCastingException,
    SEVoteCastingInvalidCompany,
    SEVoteCastingInvalidRequest,
)
from erp_models.schema.requests.request.vote_casting.vote_casting import VoteCasting


class TestVoteCasting:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"request": 12, "company": "acme"}

    def test_defaults(self) -> None:
        built = VoteCasting.model_validate(self.valid_fields())
        assert built.request == 12
        assert built.company == "acme"
        assert VoteCasting.REQUEST_MIN == 1

    def test_full_valid_construction(self) -> None:
        assert VoteCasting.model_validate(self.valid_fields()).model_dump() == self.valid_fields()

    def test_a_company_is_stripped(self) -> None:
        fields = self.valid_fields()
        fields["company"] = "  acme "
        assert VoteCasting.model_validate(fields).company == "acme"

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("request", None, SEVoteCastingInvalidRequest),
            ("request", 0, SEVoteCastingInvalidRequest),
            ("request", -3, SEVoteCastingInvalidRequest),
            ("request", True, SEVoteCastingInvalidRequest),
            ("request", "12", SEVoteCastingInvalidRequest),
            ("request", 1.5, SEVoteCastingInvalidRequest),
            ("company", None, SEVoteCastingInvalidCompany),
            ("company", "", SEVoteCastingInvalidCompany),
            ("company", "   ", SEVoteCastingInvalidCompany),
            ("company", 5, SEVoteCastingInvalidCompany),
            ("company", True, SEVoteCastingInvalidCompany),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[name] = value
        with pytest.raises(error):
            VoteCasting.model_validate(fields)

    @pytest.mark.parametrize("name", ["request", "company"])
    def test_a_missing_field_is_refused(self, name: str) -> None:
        fields = self.valid_fields()
        del fields[name]
        with pytest.raises(ValidationError):
            VoteCasting.model_validate(fields)

    def test_every_field_error_shares_the_base_exception(self) -> None:
        assert issubclass(SEVoteCastingInvalidRequest, SEInvalidVoteCastingException)
        assert issubclass(SEVoteCastingInvalidCompany, SEInvalidVoteCastingException)
        assert issubclass(SEInvalidVoteCastingException, Exception)

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["person"] = "jane"
        with pytest.raises(ValidationError):
            VoteCasting.model_validate(fields)

    def test_the_model_is_frozen(self) -> None:
        built = VoteCasting.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            built.request = 13

    def test_round_trip(self) -> None:
        built = VoteCasting.model_validate(self.valid_fields())
        assert VoteCasting.model_validate(built.model_dump()) == built
        assert VoteCasting.model_validate_json(built.model_dump_json()) == built
