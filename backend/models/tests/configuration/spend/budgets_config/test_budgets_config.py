from __future__ import annotations

# Standard library imports
from typing import Dict

# Third-party imports
import pytest
from pydantic import JsonValue, ValidationError

# First-party imports
from erp_models.configuration.spend.budgets_config.budgets_config import BudgetsConfig


class TestBudgetsConfig:
    def test_defaults(self) -> None:
        config = BudgetsConfig()
        assert config.warning_thresholds_pct == [80]
        assert config.turn_limits == {}
        assert config.default_turn_limit is None

    def test_full_valid_construction(self) -> None:
        config = BudgetsConfig(
            warning_thresholds_pct=[50, 80, 95],
            turn_limits={"triage": 5, "spec": 20},
            default_turn_limit=10,
        )
        assert config.warning_thresholds_pct == [50, 80, 95]
        assert config.turn_limits == {"triage": 5, "spec": 20}
        assert config.default_turn_limit == 10

    @pytest.mark.parametrize("name", ["warning_thresholds_pct", "turn_limits", "default_turn_limit"])
    def test_none_becomes_the_default(self, name: str) -> None:
        values: Dict[str, JsonValue] = {name: None}
        assert getattr(BudgetsConfig(**values), name) == getattr(BudgetsConfig(), name)

    @pytest.mark.parametrize(
        ("name", "value"),
        [
            ("warning_thresholds_pct", [0]),
            ("warning_thresholds_pct", [-5]),
            ("warning_thresholds_pct", [100]),
            ("warning_thresholds_pct", [80, 100]),
            ("warning_thresholds_pct", [150]),
            ("warning_thresholds_pct", [80, 50]),
            ("warning_thresholds_pct", [80, 80]),
            ("warning_thresholds_pct", []),
            ("warning_thresholds_pct", "80"),
            ("warning_thresholds_pct", [True]),
            ("warning_thresholds_pct", [80.5]),
            ("warning_thresholds_pct", ["80"]),
            ("turn_limits", {"triage": 0}),
            ("turn_limits", {"triage": -1}),
            ("turn_limits", {"triage": True}),
            ("turn_limits", {"triage": "5"}),
            ("turn_limits", {"": 5}),
            ("turn_limits", ["triage"]),
            ("default_turn_limit", 0),
            ("default_turn_limit", -1),
            ("default_turn_limit", True),
            ("default_turn_limit", "10"),
            ("default_turn_limit", 2.5),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue) -> None:
        values: Dict[str, JsonValue] = {name: value}
        with pytest.raises(Exception, match="Invalid") as raised:
            BudgetsConfig(**values)
        assert type(raised.value).__name__.startswith("SEBudgetsConfig")

    @pytest.mark.parametrize("bad", [0, 100, 101])
    def test_a_threshold_of_zero_or_of_one_hundred_or_more_is_refused(self, bad: int) -> None:
        with pytest.raises(Exception, match="Invalid") as raised:
            BudgetsConfig(warning_thresholds_pct=[bad])
        assert type(raised.value).__name__.startswith("SEBudgetsConfig")

    def test_unsorted_thresholds_are_refused(self) -> None:
        with pytest.raises(Exception, match="Invalid") as raised:
            BudgetsConfig(warning_thresholds_pct=[90, 50])
        assert type(raised.value).__name__.startswith("SEBudgetsConfig")

    def test_a_bool_is_rejected_where_a_number_is_expected(self) -> None:
        with pytest.raises(Exception, match="Invalid") as raised:
            BudgetsConfig(default_turn_limit=True)
        assert type(raised.value).__name__.startswith("SEBudgetsConfig")

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            BudgetsConfig.model_validate({"unknown": 1})

    def test_round_trip(self) -> None:
        config = BudgetsConfig(warning_thresholds_pct=[60, 90], turn_limits={"triage": 4}, default_turn_limit=8)
        assert BudgetsConfig.model_validate(config.model_dump()) == config
        assert BudgetsConfig.model_validate_json(config.model_dump_json()) == config

    def test_the_model_is_strict_and_validates_its_defaults(self) -> None:
        assert BudgetsConfig.model_config["extra"] == "forbid"
        assert BudgetsConfig.model_config["validate_default"] is True
