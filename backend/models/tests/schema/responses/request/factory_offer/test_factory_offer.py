from __future__ import annotations

from datetime import UTC, datetime
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.records.request.offer_choice.enums import OfferChoice
from erp_models.schema.responses.request.factory_offer.exceptions import (
    SEFactoryOfferChoiceWithoutDate,
    SEFactoryOfferInvalidChoice,
    SEFactoryOfferInvalidChosenAt,
    SEFactoryOfferInvalidFactoryLink,
    SEFactoryOfferInvalidOfferedAt,
    SEFactoryOfferInvalidRequest,
    SEFactoryOfferInvalidText,
    SEInvalidFactoryOfferException,
)
from erp_models.schema.responses.request.factory_offer.factory_offer import FactoryOffer


class TestFactoryOffer:
    OFFERED_AT = datetime(2026, 12, 6, 9, 30, tzinfo=UTC)

    def minimal_fields(self) -> Dict[str, JsonValue]:
        return {
            "request": 17,
            "text": "The feature factory can build this for you.",
            "offered_at": "2026-12-06T09:30:00+00:00",
        }

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            **self.minimal_fields(),
            "factory_link": "https://factory.example.com/offers/17",
            "choice": "accepted",
            "chosen_at": "2026-12-07T10:00:00+00:00",
        }

    def test_defaults(self) -> None:
        built = FactoryOffer.model_validate(self.minimal_fields())
        assert built.request == 17
        assert built.text == "The feature factory can build this for you."
        assert built.offered_at == self.OFFERED_AT
        assert built.factory_link is None
        assert built.choice is None
        assert built.chosen_at is None

    def test_full_valid_construction(self) -> None:
        built = FactoryOffer.model_validate(self.valid_fields())
        assert built.factory_link == "https://factory.example.com/offers/17"
        assert built.choice is OfferChoice.ACCEPTED
        assert built.chosen_at == datetime(2026, 12, 7, 10, 0, tzinfo=UTC)

    @pytest.mark.parametrize("name", ["factory_link", "choice", "chosen_at"])
    def test_none_becomes_the_default(self, name: str) -> None:
        fields = self.minimal_fields()
        fields[name] = None
        assert getattr(FactoryOffer.model_validate(fields), name) is None

    def test_a_text_is_stripped(self) -> None:
        fields = self.minimal_fields()
        fields["text"] = "  offer \n"
        assert FactoryOffer.model_validate(fields).text == "offer"

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("request", None, SEFactoryOfferInvalidRequest),
            ("request", True, SEFactoryOfferInvalidRequest),
            ("request", "17", SEFactoryOfferInvalidRequest),
            ("request", 1.5, SEFactoryOfferInvalidRequest),
            ("text", None, SEFactoryOfferInvalidText),
            ("text", "", SEFactoryOfferInvalidText),
            ("text", "   ", SEFactoryOfferInvalidText),
            ("text", 5, SEFactoryOfferInvalidText),
            ("offered_at", None, SEFactoryOfferInvalidOfferedAt),
            ("offered_at", "yesterday", SEFactoryOfferInvalidOfferedAt),
            ("offered_at", "2026-12-06T09:30:00", SEFactoryOfferInvalidOfferedAt),
            ("offered_at", 5, SEFactoryOfferInvalidOfferedAt),
            ("factory_link", "", SEFactoryOfferInvalidFactoryLink),
            ("factory_link", "   ", SEFactoryOfferInvalidFactoryLink),
            ("factory_link", 5, SEFactoryOfferInvalidFactoryLink),
            ("factory_link", True, SEFactoryOfferInvalidFactoryLink),
            ("choice", "maybe", SEFactoryOfferInvalidChoice),
            ("choice", "", SEFactoryOfferInvalidChoice),
            ("choice", 3, SEFactoryOfferInvalidChoice),
            ("choice", True, SEFactoryOfferInvalidChoice),
            ("chosen_at", "yesterday", SEFactoryOfferInvalidChosenAt),
            ("chosen_at", "2026-12-07T10:00:00", SEFactoryOfferInvalidChosenAt),
            ("chosen_at", 5, SEFactoryOfferInvalidChosenAt),
            ("chosen_at", True, SEFactoryOfferInvalidChosenAt),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[name] = value
        with pytest.raises(error):
            FactoryOffer.model_validate(fields)

    @pytest.mark.parametrize("name", ["request", "text", "offered_at"])
    def test_a_missing_required_field_is_refused(self, name: str) -> None:
        fields = self.minimal_fields()
        del fields[name]
        with pytest.raises(ValidationError):
            FactoryOffer.model_validate(fields)

    @pytest.mark.parametrize("name", ["choice", "chosen_at"])
    def test_a_choice_without_its_date_or_the_reverse_is_refused(self, name: str) -> None:
        fields = self.valid_fields()
        fields[name] = None
        with pytest.raises(SEFactoryOfferChoiceWithoutDate):
            FactoryOffer.model_validate(fields)

    @pytest.mark.parametrize(
        "error",
        [
            SEFactoryOfferChoiceWithoutDate,
            SEFactoryOfferInvalidChoice,
            SEFactoryOfferInvalidChosenAt,
            SEFactoryOfferInvalidFactoryLink,
            SEFactoryOfferInvalidOfferedAt,
            SEFactoryOfferInvalidRequest,
            SEFactoryOfferInvalidText,
        ],
    )
    def test_every_exception_shares_the_model_base(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidFactoryOfferException)
        assert issubclass(SEInvalidFactoryOfferException, Exception)

    def test_the_offer_holds_no_price(self) -> None:
        assert "price" not in FactoryOffer.model_fields

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["price"] = 100
        with pytest.raises(ValidationError):
            FactoryOffer.model_validate(fields)

    def test_the_model_is_frozen(self) -> None:
        built = FactoryOffer.model_validate(self.minimal_fields())
        with pytest.raises(ValidationError):
            built.text = "other"

    def test_round_trip(self) -> None:
        built = FactoryOffer.model_validate(self.valid_fields())
        dumped = built.model_dump(mode="json")
        assert dumped["choice"] == "accepted"
        assert FactoryOffer.model_validate(dumped) == built
        assert FactoryOffer.model_validate_json(built.model_dump_json()) == built
