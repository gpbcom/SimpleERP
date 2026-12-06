from __future__ import annotations

# Standard library imports
import re
from pathlib import Path
from typing import Dict

# Third-party imports
import pytest
import yaml
from pydantic import JsonValue

# First-party imports
from erp_models.catalogs.copy.masking.catalog import MaskingCatalog
from erp_models.configuration.copy.copies_config.copies_config import CopiesConfig
from erp_models.configuration.platform.devops_config.devops_config import DevOpsConfig


class TestCopiesConf:
    CONF_DIR = Path(__file__).resolve().parents[2] / "conf"

    def read_app(self) -> Dict[str, Dict[str, JsonValue]]:
        content = yaml.safe_load((self.CONF_DIR / "app.yaml").read_text(encoding="utf-8"))
        return content or {}

    def load_catalog(self) -> MaskingCatalog:
        return MaskingCatalog.load(self.CONF_DIR / "catalogs" / "masking.yaml")

    def test_the_app_file_holds_the_copies_section(self) -> None:
        assert isinstance(self.read_app().get("copies"), dict)

    def test_the_copies_section_writes_out_every_field(self) -> None:
        assert set(self.read_app()["copies"]) == set(CopiesConfig.model_fields)

    def test_the_copies_section_is_at_its_defaults(self) -> None:
        assert CopiesConfig.model_validate(self.read_app()["copies"]) == CopiesConfig()

    def test_the_whole_file_loads_into_the_root_configuration(self) -> None:
        assert DevOpsConfig.model_validate(self.read_app()).copies == CopiesConfig()

    def test_the_masking_catalog_loads(self) -> None:
        assert self.load_catalog().mask

    @pytest.mark.parametrize(
        "field",
        ["name", "first_name", "last_name", "email", "phone", "address", "iban", "bic", "birth_date"],
    )
    def test_the_default_rules_list_the_personal_data_field(self, field: str) -> None:
        assert field in self.load_catalog().default.personal_data_fields

    @pytest.mark.parametrize("field", ["password", "token", "api_key", "secret"])
    def test_the_default_rules_list_the_secret_field(self, field: str) -> None:
        assert field in self.load_catalog().default.secret_fields

    @pytest.mark.parametrize(
        "sample",
        [
            "write to jane.doe@example.com today",
            "call +33 6 12 34 56 78 now",
            "account FR7630006000011234567890189 here",
            "Authorization: Bearer abc123.def-456",
        ],
    )
    def test_the_default_text_patterns_match_the_sample(self, sample: str) -> None:
        patterns = self.load_catalog().default.text_patterns
        assert any(re.search(pattern, sample) for pattern in patterns)

    def test_the_countries_are_a_mapping(self) -> None:
        assert isinstance(self.load_catalog().countries, dict)
