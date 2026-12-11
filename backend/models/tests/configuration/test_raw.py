from __future__ import annotations

from typing import Dict

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.configuration.exceptions import SERawConfigurationInvalidRoot
from erp_models.configuration.raw import RawConfiguration


class TestRawConfiguration:
    def test_defaults(self) -> None:
        assert RawConfiguration().root == {}

    def test_full_valid_construction(self) -> None:
        document: Dict[str, JsonValue] = {"a": 1, "b": {"c": [1, "x", None, True]}}
        assert RawConfiguration(document).root == document

    def test_none_becomes_the_default(self) -> None:
        assert RawConfiguration(None).root == {}

    @pytest.mark.parametrize("value", [[], "text", 3, True])
    def test_rejects_bad_values(self, value: JsonValue) -> None:
        with pytest.raises(SERawConfigurationInvalidRoot):
            RawConfiguration.model_validate(value)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(SERawConfigurationInvalidRoot):
            RawConfiguration.model_validate({1: "x"})

    def test_is_frozen(self) -> None:
        model = RawConfiguration({"a": 1})
        with pytest.raises(ValidationError):
            model.root = {}

    def test_round_trip(self) -> None:
        model = RawConfiguration({"a": 1, "b": {"c": [1, "x", None, True]}})
        assert RawConfiguration.model_validate(model.model_dump()) == model
        assert RawConfiguration.model_validate_json(model.model_dump_json()) == model
