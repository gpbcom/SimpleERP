from __future__ import annotations

from pathlib import Path
from typing import Dict

import yaml
from pydantic import JsonValue

from erp_models.configuration.agent.quality_config.quality_config import QualityConfig
from erp_models.configuration.platform.devops_config.devops_config import DevOpsConfig
from erp_models.configuration.platform.store_config.store_config import StoreConfig
from erp_models.configuration.spend.budgets_config.budgets_config import BudgetsConfig


class TestAppYaml:
    CONF_FILE = Path(__file__).resolve().parents[2] / "conf" / "app.yaml"

    def read_mapping(self) -> Dict[str, JsonValue]:
        content = yaml.safe_load(self.CONF_FILE.read_text(encoding="utf-8"))
        return content or {}

    def test_the_file_exists_in_the_conf_folder_of_the_service(self) -> None:
        assert self.CONF_FILE.is_file()

    def test_the_file_validates_as_a_devops_config(self) -> None:
        assert isinstance(DevOpsConfig.model_validate(self.read_mapping()), DevOpsConfig)

    def test_the_file_writes_out_every_default(self) -> None:
        assert DevOpsConfig.model_validate(self.read_mapping()) == DevOpsConfig()

    def test_the_keys_of_the_file_are_exactly_the_fields_of_the_model(self) -> None:
        assert set(self.read_mapping()) == set(DevOpsConfig.model_fields)

    def test_the_file_holds_neither_a_host_nor_a_port(self) -> None:
        keys = set(self.read_mapping())
        assert keys.isdisjoint({"host", "port"})

    def test_the_file_writes_out_the_three_store_paths(self) -> None:
        assert self.read_mapping()["store"] == {
            "runs_path": "data/agent_runs.jsonl",
            "rights_path": "data/agent_rights.jsonl",
            "audit_path": "data/audit.jsonl",
        }

    def test_devops_config_loads_the_store_section(self) -> None:
        config = DevOpsConfig.model_validate(self.read_mapping())
        assert config.store == StoreConfig()

    def test_the_file_writes_out_every_budgets_default(self) -> None:
        assert self.read_mapping()["budgets"] == {
            "warning_thresholds_pct": [80],
            "turn_limits": {},
            "default_turn_limit": None,
        }

    def test_the_file_writes_out_the_quality_default(self) -> None:
        assert self.read_mapping()["quality"] == {"min_runs": 10}

    def test_devops_config_loads_the_budgets_and_quality_sections(self) -> None:
        config = DevOpsConfig.model_validate(self.read_mapping())
        assert config.budgets == BudgetsConfig()
        assert config.quality == QualityConfig()
