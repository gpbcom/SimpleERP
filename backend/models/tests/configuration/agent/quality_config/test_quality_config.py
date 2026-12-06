from __future__ import annotations

# Standard library imports
from typing import Dict

# Third-party imports
import pytest
from pydantic import JsonValue, ValidationError

# First-party imports
from erp_models.configuration.agent.quality_config.quality_config import QualityConfig


class TestQualityConfig:
    def test_defaults(self) -> None:
        assert QualityConfig().min_runs == 10

    def test_full_valid_construction(self) -> None:
        assert QualityConfig(min_runs=25).min_runs == 25

    def test_none_becomes_the_default(self) -> None:
        values: Dict[str, JsonValue] = {"min_runs": None}
        assert QualityConfig(**values).min_runs == QualityConfig().min_runs

    @pytest.mark.parametrize("value", [0, -3, True, False, "10", 2.5, []])
    def test_rejects_bad_values(self, value: JsonValue) -> None:
        values: Dict[str, JsonValue] = {"min_runs": value}
        with pytest.raises(Exception, match="Invalid") as raised:
            QualityConfig(**values)
        assert type(raised.value).__name__.startswith("SEQualityConfig")

    def test_a_bool_is_rejected(self) -> None:
        with pytest.raises(Exception, match="Invalid") as raised:
            QualityConfig(min_runs=True)
        assert type(raised.value).__name__.startswith("SEQualityConfig")

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            QualityConfig.model_validate({"unknown": 1})

    def test_round_trip(self) -> None:
        config = QualityConfig(min_runs=7)
        assert QualityConfig.model_validate(config.model_dump()) == config
        assert QualityConfig.model_validate_json(config.model_dump_json()) == config

    def test_the_model_is_strict_and_validates_its_defaults(self) -> None:
        assert QualityConfig.model_config["extra"] == "forbid"
        assert QualityConfig.model_config["validate_default"] is True
