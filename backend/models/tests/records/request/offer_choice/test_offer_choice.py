from __future__ import annotations

from datetime import UTC, datetime
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.records.request.offer_choice.enums import OfferChoice
from erp_models.records.request.offer_choice.exceptions import (
    SEInvalidRequestOfferChoiceException,
    SERequestOfferChoiceInvalidChoice,
    SERequestOfferChoiceInvalidChosenAt,
    SERequestOfferChoiceInvalidCompany,
    SERequestOfferChoiceInvalidRequest,
)
from erp_models.records.request.offer_choice.offer_choice import RequestOfferChoice


class TestRequestOfferChoice:
    CHOSEN_AT = datetime(2026, 12, 6, 9, 30, tzinfo=UTC)

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"request": 17, "company": "acme", "choice": "accepted", "chosen_at": "2026-12-06T09:30:00+00:00"}

    def test_defaults(self) -> None:
        built = RequestOfferChoice.model_validate(self.valid_fields())
        assert built.request == 17
        assert built.company == "acme"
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
        assert RequestOfferChoice.model_validate(fields).company == "acme"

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
