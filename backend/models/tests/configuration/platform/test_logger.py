from __future__ import annotations

from typing import Dict

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.configuration.platform.exceptions import SELoggerConfigurationInvalidRoot
from erp_models.configuration.platform.logger import LoggerConfiguration


class TestLoggerConfiguration:
    def test_defaults(self) -> None:
        assert LoggerConfiguration().root == {}

    def test_full_valid_construction(self) -> None:
        document: Dict[str, JsonValue] = {"a": 1, "b": {"c": [1, "x", None, True]}}
        assert LoggerConfiguration(document).root == document

    def test_none_becomes_the_default(self) -> None:
        assert LoggerConfiguration(None).root == {}

    @pytest.mark.parametrize("value", [[], "text", 3, True])
    def test_rejects_bad_values(self, value: JsonValue) -> None:
        with pytest.raises(SELoggerConfigurationInvalidRoot):
            LoggerConfiguration.model_validate(value)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(SELoggerConfigurationInvalidRoot):
            LoggerConfiguration.model_validate({1: "x"})

    def test_is_frozen(self) -> None:
        model = LoggerConfiguration({"a": 1})
        with pytest.raises(ValidationError):
            model.root = {}

    def test_round_trip(self) -> None:
        model = LoggerConfiguration({"a": 1, "b": {"c": [1, "x", None, True]}})
        assert LoggerConfiguration.model_validate(model.model_dump()) == model
        assert LoggerConfiguration.model_validate_json(model.model_dump_json()) == model
