from __future__ import annotations

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.records.request.offer_choice.enums import OfferChoice
from erp_models.schema.requests.request.offer_choosing.exceptions import (
    SEInvalidOfferChoosingException,
    SEOfferChoosingInvalidChoice,
)
from erp_models.schema.requests.request.offer_choosing.offer_choosing import OfferChoosing


class TestOfferChoosing:
    def test_defaults(self) -> None:
        assert OfferChoosing.model_validate({"choice": "accepted"}).choice is OfferChoice.ACCEPTED

    @pytest.mark.parametrize("choice", list(OfferChoice))
    def test_full_valid_construction(self, choice: OfferChoice) -> None:
        assert OfferChoosing(choice=choice).model_dump(mode="json") == {"choice": choice.value}

    def test_none_becomes_the_default(self) -> None:
        with pytest.raises(SEOfferChoosingInvalidChoice):
            OfferChoosing.model_validate({"choice": None})

    @pytest.mark.parametrize("value", [None, "maybe", "", "ACCEPTED", 3, True, ["accepted"]])
    def test_rejects_bad_values(self, value: JsonValue) -> None:
        with pytest.raises(SEOfferChoosingInvalidChoice):
            OfferChoosing.model_validate({"choice": value})

    def test_a_missing_choice_is_refused(self) -> None:
        with pytest.raises(ValidationError):
            OfferChoosing.model_validate({})

    def test_every_field_error_shares_the_base_exception(self) -> None:
        assert issubclass(SEOfferChoosingInvalidChoice, SEInvalidOfferChoosingException)
        assert issubclass(SEInvalidOfferChoosingException, Exception)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            OfferChoosing.model_validate({"choice": "accepted", "company": "acme"})

    def test_the_model_is_frozen(self) -> None:
        built = OfferChoosing(choice=OfferChoice.ACCEPTED)
        with pytest.raises(ValidationError):
            built.choice = OfferChoice.DECLINED

    def test_round_trip(self) -> None:
        built = OfferChoosing(choice=OfferChoice.DECLINED)
        assert OfferChoosing.model_validate(built.model_dump(mode="json")) == built
        assert OfferChoosing.model_validate_json(built.model_dump_json()) == built
