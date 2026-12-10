from __future__ import annotations

import json
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.base.opaque_id import OpaqueId
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.schema.requests.request.vote.casting import VoteCasting
from erp_models.schema.requests.request.vote.exceptions import (
    SEInvalidVoteCastingException,
    SEVoteCastingInvalidCompany,
    SEVoteCastingInvalidRequest,
)


class TestVoteCasting:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"request": 12, "company": "acme"}

    def test_defaults(self) -> None:
        built = VoteCasting.model_validate(self.valid_fields())
        assert built.request == 12
        assert built.company == CompanyId(value="acme")
        assert VoteCasting.REQUEST_MIN == 1

    def test_full_valid_construction(self) -> None:
        assert VoteCasting.model_validate(self.valid_fields()).model_dump() == self.valid_fields()

    def test_a_company_is_stripped(self) -> None:
        fields = self.valid_fields()
        fields["company"] = "  acme "
        assert VoteCasting.model_validate(fields).company == CompanyId(value="acme")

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

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("company", CompanyId),
        ],
    )
    def test_an_id_is_built_from_a_text_a_record_or_an_instance(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        expected = kind(value=text)
        for given in (text, {"value": text}, expected):
            built = VoteCasting.model_validate({**self.valid_fields(), field: given})
            assert getattr(built, field) == expected
            assert type(getattr(built, field)) is kind

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("company", CompanyId),
        ],
    )
    def test_an_id_is_written_as_its_text(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        built = VoteCasting.model_validate({**self.valid_fields(), field: text})
        assert built.model_dump()[field] == text
        assert built.model_dump(mode="json")[field] == text
        assert json.loads(built.model_dump_json())[field] == text
        assert VoteCasting.model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind", "error"),
        [
            ("company", CompanyId, SEVoteCastingInvalidCompany),
        ],
    )
    def test_an_id_of_another_kind_is_refused_with_the_field_exception(
        self, field: str, kind: Type[OpaqueId], error: Type[Exception]
    ) -> None:
        other = RecordId if kind is CompanyId else CompanyId
        with pytest.raises(error):
            VoteCasting.model_validate({**self.valid_fields(), field: other(value=self.sample_ids()[field])})

    def sample_ids(self) -> Dict[str, str]:
        return {"company": "C-7"}
