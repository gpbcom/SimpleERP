from __future__ import annotations

import json
from typing import Dict, Type

import pytest
from pydantic import BaseModel, JsonValue, ValidationError

from erp_models.base.opaque_id import OpaqueId
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.company.exceptions import (
    SECompanyProfileInvalidCompanyId,
    SECompanyProfileInvalidCountry,
    SECompanyProfileInvalidSectors,
    SEInvalidCompanyProfileException,
)
from erp_models.records.copy.company.profile import CompanyProfile


class TestCompanyProfile:
    def minimal_fields(self) -> Dict[str, JsonValue]:
        return {"company_id": "co-1", "country": "FR"}

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"company_id": "co-1", "country": "fr", "sectors": ["SC01", "SC12"]}

    def test_a_company_profile_is_a_pydantic_model(self) -> None:
        assert issubclass(CompanyProfile, BaseModel)

    def test_defaults(self) -> None:
        built = CompanyProfile.model_validate(self.minimal_fields())
        assert (built.company_id, built.country, built.sectors) == (CompanyId(value="co-1"), "FR", None)

    def test_full_valid_construction(self) -> None:
        built = CompanyProfile.model_validate(self.valid_fields())
        assert built.company_id == CompanyId(value="co-1")
        assert built.country == "FR"
        assert built.sectors == ["SC01", "SC12"]

    def test_the_profile_is_frozen(self) -> None:
        built = CompanyProfile.model_validate(self.minimal_fields())
        with pytest.raises(ValidationError):
            built.country = "DE"

    def test_none_becomes_the_default(self) -> None:
        values = self.minimal_fields()
        values["sectors"] = None
        assert CompanyProfile.model_validate(values).sectors is None

    def test_an_empty_list_of_sectors_is_valid_and_differs_from_unknown(self) -> None:
        values = self.minimal_fields()
        values["sectors"] = []
        assert CompanyProfile.model_validate(values).sectors == []

    def test_a_company_id_is_stripped(self) -> None:
        values = self.minimal_fields()
        values["company_id"] = "  co-1 "
        assert CompanyProfile.model_validate(values).company_id == CompanyId(value="co-1")

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("company_id", "", SECompanyProfileInvalidCompanyId),
            ("company_id", "   ", SECompanyProfileInvalidCompanyId),
            ("company_id", None, SECompanyProfileInvalidCompanyId),
            ("company_id", 5, SECompanyProfileInvalidCompanyId),
            ("country", "", SECompanyProfileInvalidCountry),
            ("country", "F", SECompanyProfileInvalidCountry),
            ("country", "FRA", SECompanyProfileInvalidCountry),
            ("country", "F1", SECompanyProfileInvalidCountry),
            ("country", None, SECompanyProfileInvalidCountry),
            ("country", 5, SECompanyProfileInvalidCountry),
            ("sectors", "SC01", SECompanyProfileInvalidSectors),
            ("sectors", ["sc01"], SECompanyProfileInvalidSectors),
            ("sectors", ["SC1"], SECompanyProfileInvalidSectors),
            ("sectors", ["SC001"], SECompanyProfileInvalidSectors),
            ("sectors", ["XX01"], SECompanyProfileInvalidSectors),
            ("sectors", [""], SECompanyProfileInvalidSectors),
            ("sectors", [5], SECompanyProfileInvalidSectors),
            ("sectors", True, SECompanyProfileInvalidSectors),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        values = self.valid_fields()
        values[name] = value
        with pytest.raises(error):
            CompanyProfile.model_validate(values)

    @pytest.mark.parametrize(
        "error",
        [SECompanyProfileInvalidCompanyId, SECompanyProfileInvalidCountry, SECompanyProfileInvalidSectors],
    )
    def test_every_field_error_shares_the_base_exception(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidCompanyProfileException)

    def test_rejects_unknown_keys(self) -> None:
        values = self.valid_fields()
        values["extra"] = "x"
        with pytest.raises(ValidationError):
            CompanyProfile.model_validate(values)

    def test_round_trip(self) -> None:
        built = CompanyProfile.model_validate(self.valid_fields())
        assert CompanyProfile.model_validate(built.model_dump()) == built
        assert CompanyProfile.model_validate(built.model_dump(mode="json")) == built
        assert CompanyProfile.model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("company_id", CompanyId),
        ],
    )
    def test_an_id_is_built_from_a_text_a_record_or_an_instance(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        expected = kind(value=text)
        for given in (text, {"value": text}, expected):
            built = CompanyProfile.model_validate({**self.valid_fields(), field: given})
            assert getattr(built, field) == expected
            assert type(getattr(built, field)) is kind

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("company_id", CompanyId),
        ],
    )
    def test_an_id_is_written_as_its_text(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        built = CompanyProfile.model_validate({**self.valid_fields(), field: text})
        assert built.model_dump()[field] == text
        assert built.model_dump(mode="json")[field] == text
        assert json.loads(built.model_dump_json())[field] == text
        assert CompanyProfile.model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind", "error"),
        [
            ("company_id", CompanyId, SECompanyProfileInvalidCompanyId),
        ],
    )
    def test_an_id_of_another_kind_is_refused_with_the_field_exception(
        self, field: str, kind: Type[OpaqueId], error: Type[Exception]
    ) -> None:
        other = RecordId if kind is CompanyId else CompanyId
        with pytest.raises(error):
            CompanyProfile.model_validate({**self.valid_fields(), field: other(value=self.sample_ids()[field])})

    def sample_ids(self) -> Dict[str, str]:
        return {"company_id": "C-7"}
