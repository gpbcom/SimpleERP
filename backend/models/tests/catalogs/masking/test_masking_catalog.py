from __future__ import annotations

# Standard library imports
from pathlib import Path
from typing import Dict, Type

# Third-party imports
import pytest
from pydantic import JsonValue, ValidationError

# First-party imports
from erp_models.catalogs.masking.exceptions import (
    SEInvalidMaskingCatalogException,
    SEMaskingCatalogInvalidCountries,
    SEMaskingCatalogInvalidMask,
    SEMaskingCatalogUnreadable,
)
from erp_models.catalogs.masking.masking_catalog import MaskingCatalog
from erp_models.catalogs.masking.masking_rules import MaskingRules


class TestMaskingCatalog:
    DEFAULT = MaskingRules(personal_data_fields=["name"], secret_fields=["token"])
    FRENCH = MaskingRules(personal_data_fields=["siret"])

    def test_defaults(self) -> None:
        catalog = MaskingCatalog(mask="[masked]", default=self.DEFAULT)
        assert catalog.mask == "[masked]"
        assert catalog.default == self.DEFAULT
        assert catalog.countries == {}

    def test_full_valid_construction(self) -> None:
        catalog = MaskingCatalog(mask="***", default=self.DEFAULT, countries={"FR": self.FRENCH})
        assert catalog.mask == "***"
        assert catalog.countries == {"FR": self.FRENCH}

    def test_none_becomes_the_default(self) -> None:
        catalog = MaskingCatalog(mask="***", default=self.DEFAULT, countries=None)
        assert catalog.countries == {}

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("mask", "", SEMaskingCatalogInvalidMask),
            ("mask", "   ", SEMaskingCatalogInvalidMask),
            ("mask", 4, SEMaskingCatalogInvalidMask),
            ("countries", ["FR"], SEMaskingCatalogInvalidCountries),
            ("countries", {"FRA": {}}, SEMaskingCatalogInvalidCountries),
            ("countries", {"fr": {}}, SEMaskingCatalogInvalidCountries),
            ("countries", {"": {}}, SEMaskingCatalogInvalidCountries),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        values: Dict[str, JsonValue] = {"mask": "***", "default": {}, name: value}
        with pytest.raises(error) as raised:
            MaskingCatalog(**values)
        assert isinstance(raised.value, SEInvalidMaskingCatalogException)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            MaskingCatalog.model_validate({"mask": "***", "default": {}, "unknown": 1})

    def test_round_trip(self) -> None:
        catalog = MaskingCatalog(mask="***", default=self.DEFAULT, countries={"FR": self.FRENCH})
        assert MaskingCatalog.model_validate(catalog.model_dump()) == catalog
        assert MaskingCatalog.model_validate_json(catalog.model_dump_json()) == catalog

    def test_rules_for_a_known_country_are_its_own(self) -> None:
        catalog = MaskingCatalog(mask="***", default=self.DEFAULT, countries={"FR": self.FRENCH})
        assert catalog.rules_for("FR") == self.FRENCH

    def test_rules_for_an_unknown_country_are_the_default(self) -> None:
        catalog = MaskingCatalog(mask="***", default=self.DEFAULT, countries={"FR": self.FRENCH})
        assert catalog.rules_for("DE") == self.DEFAULT

    def test_the_unreadable_exception_is_the_catalogs_own(self) -> None:
        assert MaskingCatalog.UNREADABLE is SEMaskingCatalogUnreadable

    def test_a_missing_file_is_unreadable(self, tmp_path: Path) -> None:
        with pytest.raises(SEMaskingCatalogUnreadable):
            MaskingCatalog.load(tmp_path / "missing.yaml")

    def test_a_file_that_is_not_a_mapping_is_unreadable(self, tmp_path: Path) -> None:
        path = tmp_path / "list.yaml"
        path.write_text("- a\n- b\n", encoding="utf-8")
        with pytest.raises(SEMaskingCatalogUnreadable):
            MaskingCatalog.load(path)

    def test_a_valid_file_is_loaded(self, tmp_path: Path) -> None:
        path = tmp_path / "ok.yaml"
        path.write_text(
            'mask: "[x]"\ndefault:\n  personal_data_fields: [Name]\n  secret_fields: [token]\n'
            "countries:\n  FR:\n    personal_data_fields: [siret]\n",
            encoding="utf-8",
        )
        catalog = MaskingCatalog.load(path)
        assert catalog.mask == "[x]"
        assert catalog.default.personal_data_fields == ["name"]
        assert catalog.rules_for("FR").personal_data_fields == ["siret"]
