from __future__ import annotations

# Standard library imports
from typing import Dict, Type

# Third-party imports
import pytest
from pydantic import JsonValue, ValidationError

# First-party imports
from erp_models.catalogs.copy.masking.exceptions import (
    SEInvalidMaskingRulesException,
    SEMaskingRulesInvalidPersonalDataFields,
    SEMaskingRulesInvalidSecretFields,
    SEMaskingRulesInvalidTextPatterns,
)
from erp_models.catalogs.copy.masking.rules import MaskingRules


class TestMaskingRules:
    def test_defaults(self) -> None:
        rules = MaskingRules()
        assert rules.personal_data_fields == []
        assert rules.secret_fields == []
        assert rules.text_patterns == []

    def test_full_valid_construction(self) -> None:
        rules = MaskingRules(personal_data_fields=["name", "iban"], secret_fields=["token"], text_patterns=[r"\d+"])
        assert rules.personal_data_fields == ["name", "iban"]
        assert rules.secret_fields == ["token"]
        assert rules.text_patterns == [r"\d+"]

    @pytest.mark.parametrize("name", ["personal_data_fields", "secret_fields", "text_patterns"])
    def test_none_becomes_the_default(self, name: str) -> None:
        values: Dict[str, JsonValue] = {name: None}
        assert getattr(MaskingRules(**values), name) == []

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("personal_data_fields", "name", SEMaskingRulesInvalidPersonalDataFields),
            ("personal_data_fields", [""], SEMaskingRulesInvalidPersonalDataFields),
            ("personal_data_fields", ["   "], SEMaskingRulesInvalidPersonalDataFields),
            ("personal_data_fields", [3], SEMaskingRulesInvalidPersonalDataFields),
            ("secret_fields", "token", SEMaskingRulesInvalidSecretFields),
            ("secret_fields", [""], SEMaskingRulesInvalidSecretFields),
            ("secret_fields", [None], SEMaskingRulesInvalidSecretFields),
            ("text_patterns", r"\d+", SEMaskingRulesInvalidTextPatterns),
            ("text_patterns", ["(unclosed"], SEMaskingRulesInvalidTextPatterns),
            ("text_patterns", [""], SEMaskingRulesInvalidTextPatterns),
            ("text_patterns", [4], SEMaskingRulesInvalidTextPatterns),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        values: Dict[str, JsonValue] = {name: value}
        with pytest.raises(error) as raised:
            MaskingRules(**values)
        assert isinstance(raised.value, SEInvalidMaskingRulesException)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            MaskingRules.model_validate({"unknown": 1})

    def test_round_trip(self) -> None:
        rules = MaskingRules(personal_data_fields=["name"], secret_fields=["token"], text_patterns=[r"\d+"])
        assert MaskingRules.model_validate(rules.model_dump()) == rules
        assert MaskingRules.model_validate_json(rules.model_dump_json()) == rules

    def test_field_names_are_stripped_and_lower_cased(self) -> None:
        rules = MaskingRules(personal_data_fields=[" Name ", "IBAN"], secret_fields=[" API_Key"])
        assert rules.personal_data_fields == ["name", "iban"]
        assert rules.secret_fields == ["api_key"]

    def test_the_model_is_frozen(self) -> None:
        with pytest.raises(ValidationError):
            MaskingRules().secret_fields = ["x"]  # type: ignore[misc]
