from __future__ import annotations

import json
from datetime import UTC, datetime
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.base.opaque_id import OpaqueId
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.request.offer.choice import RequestOfferChoice
from erp_models.records.request.offer.enums import OfferChoice
from erp_models.records.request.offer.exceptions import (
    SEInvalidRequestOfferChoiceException,
    SERequestOfferChoiceInvalidChoice,
    SERequestOfferChoiceInvalidChosenAt,
    SERequestOfferChoiceInvalidCompany,
    SERequestOfferChoiceInvalidRequest,
)


class TestRequestOfferChoice:
    CHOSEN_AT = datetime(2026, 12, 6, 9, 30, tzinfo=UTC)

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"request": 17, "company": "acme", "choice": "accepted", "chosen_at": "2026-12-06T09:30:00+00:00"}

    def test_defaults(self) -> None:
        built = RequestOfferChoice.model_validate(self.valid_fields())
        assert built.request == 17
        assert built.company == CompanyId(value="acme")
        assert built.choice is OfferChoice.ACCEPTED
        assert built.chosen_at == self.CHOSEN_AT

    def test_full_valid_construction(self) -> None:
        built = RequestOfferChoice(request=204, company="acme", choice=OfferChoice.DECLINED, chosen_at=self.CHOSEN_AT)
        assert built.request == 204
        assert built.choice is OfferChoice.DECLINED

    @pytest.mark.parametrize(
        ("field", "error"),
        [
            ("request", SERequestOfferChoiceInvalidRequest),
            ("company", SERequestOfferChoiceInvalidCompany),
            ("choice", SERequestOfferChoiceInvalidChoice),
            ("chosen_at", SERequestOfferChoiceInvalidChosenAt),
        ],
    )
    def test_none_becomes_the_default(self, field: str, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = None
        with pytest.raises(error):
            RequestOfferChoice.model_validate(fields)

    def test_a_company_is_stripped(self) -> None:
        fields = self.valid_fields()
        fields["company"] = "  acme "
        assert RequestOfferChoice.model_validate(fields).company == CompanyId(value="acme")

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("request", None, SERequestOfferChoiceInvalidRequest),
            ("request", 0, SERequestOfferChoiceInvalidRequest),
            ("request", True, SERequestOfferChoiceInvalidRequest),
            ("request", "17", SERequestOfferChoiceInvalidRequest),
            ("company", None, SERequestOfferChoiceInvalidCompany),
            ("company", "", SERequestOfferChoiceInvalidCompany),
            ("company", "   ", SERequestOfferChoiceInvalidCompany),
            ("company", 5, SERequestOfferChoiceInvalidCompany),
            ("choice", None, SERequestOfferChoiceInvalidChoice),
            ("choice", "maybe", SERequestOfferChoiceInvalidChoice),
            ("choice", "", SERequestOfferChoiceInvalidChoice),
            ("choice", 3, SERequestOfferChoiceInvalidChoice),
            ("choice", True, SERequestOfferChoiceInvalidChoice),
            ("chosen_at", None, SERequestOfferChoiceInvalidChosenAt),
            ("chosen_at", "", SERequestOfferChoiceInvalidChosenAt),
            ("chosen_at", "yesterday", SERequestOfferChoiceInvalidChosenAt),
            ("chosen_at", "2026-12-06T09:30:00", SERequestOfferChoiceInvalidChosenAt),
            ("chosen_at", 5, SERequestOfferChoiceInvalidChosenAt),
            ("chosen_at", True, SERequestOfferChoiceInvalidChosenAt),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            RequestOfferChoice.model_validate(fields)

    def test_a_naive_datetime_is_refused(self) -> None:
        with pytest.raises(SERequestOfferChoiceInvalidChosenAt):
            RequestOfferChoice(
                request=1, company="acme", choice=OfferChoice.ACCEPTED, chosen_at=datetime(2026, 12, 6, 9, 30)
            )

    @pytest.mark.parametrize("field", ["request", "company", "choice", "chosen_at"])
    def test_a_missing_required_field_is_refused(self, field: str) -> None:
        fields = self.valid_fields()
        del fields[field]
        with pytest.raises(ValidationError):
            RequestOfferChoice.model_validate(fields)

    @pytest.mark.parametrize(
        "error",
        [
            SERequestOfferChoiceInvalidChoice,
            SERequestOfferChoiceInvalidChosenAt,
            SERequestOfferChoiceInvalidCompany,
            SERequestOfferChoiceInvalidRequest,
        ],
    )
    def test_every_field_exception_shares_the_model_base(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidRequestOfferChoiceException)
        assert issubclass(SEInvalidRequestOfferChoiceException, Exception)

    def test_the_model_is_frozen(self) -> None:
        built = RequestOfferChoice.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            built.choice = OfferChoice.DECLINED

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["internal_note"] = "hidden"
        with pytest.raises(ValidationError):
            RequestOfferChoice.model_validate(fields)

    def test_round_trip(self) -> None:
        built = RequestOfferChoice(request=9, company="acme", choice=OfferChoice.DECLINED, chosen_at=self.CHOSEN_AT)
        dumped = built.model_dump(mode="json")
        assert dumped["choice"] == "declined"
        assert RequestOfferChoice.model_validate(dumped) == built
        assert RequestOfferChoice.model_validate_json(built.model_dump_json()) == built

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
            built = RequestOfferChoice.model_validate({**self.valid_fields(), field: given})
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
        built = RequestOfferChoice.model_validate({**self.valid_fields(), field: text})
        assert built.model_dump()[field] == text
        assert built.model_dump(mode="json")[field] == text
        assert json.loads(built.model_dump_json())[field] == text
        assert RequestOfferChoice.model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind", "error"),
        [
            ("company", CompanyId, SERequestOfferChoiceInvalidCompany),
        ],
    )
    def test_an_id_of_another_kind_is_refused_with_the_field_exception(
        self, field: str, kind: Type[OpaqueId], error: Type[Exception]
    ) -> None:
        other = RecordId if kind is CompanyId else CompanyId
        with pytest.raises(error):
            RequestOfferChoice.model_validate({**self.valid_fields(), field: other(value=self.sample_ids()[field])})

    def sample_ids(self) -> Dict[str, str]:
        return {"company": "C-7"}
