from __future__ import annotations

from pathlib import Path
from typing import Dict

import yaml
from pydantic import JsonValue

from erp_models.configuration.agent.quality import QualityConfig
from erp_models.configuration.platform.database_choice import DatabaseChoice
from erp_models.configuration.platform.devops import DevOpsConfig
from erp_models.configuration.spend.budgets import BudgetsConfig


class TestAppYaml:
    """The tests of the configuration file ``conf/app.yaml`` of the service.

    Attributes:
        CONF_FILE (Path): The path of the configuration file.
    """

    CONF_FILE = Path(__file__).resolve().parents[2] / "conf" / "app.yaml"

    def read_mapping(self) -> Dict[str, JsonValue]:
        """Read the configuration file.

        Returns:
            The content of the file, an empty mapping when the file is empty.
        """
        content = yaml.safe_load(self.CONF_FILE.read_text(encoding="utf-8"))
        return content or {}

    def test_the_file_exists_in_the_conf_folder_of_the_service(self) -> None:
        """Check that the configuration file exists in the ``conf`` folder of the service."""
        assert self.CONF_FILE.is_file()

    def test_the_file_validates_as_a_devops_config(self) -> None:
        """Check that the configuration file validates as a ``DevOpsConfig``."""
        assert isinstance(DevOpsConfig.model_validate(self.read_mapping()), DevOpsConfig)

    def test_the_file_writes_out_every_default(self) -> None:
        """Check that the configuration file validates to the same configuration as the defaults of ``DevOpsConfig``."""
        assert DevOpsConfig.model_validate(self.read_mapping()) == DevOpsConfig()

    def test_the_keys_of_the_file_are_exactly_the_fields_of_the_model(self) -> None:
        """Check that the top-level keys of the file are exactly the fields of ``DevOpsConfig``."""
        assert set(self.read_mapping()) == set(DevOpsConfig.model_fields)

    def test_the_file_holds_neither_a_host_nor_a_port(self) -> None:
        """Check that the file has no ``host`` and no ``port`` key."""
        keys = set(self.read_mapping())
        assert keys.isdisjoint({"host", "port"})

    def test_the_database_section_names_only_the_database_and_its_host(self) -> None:
        """Check that the ``database`` section is exactly ``name: devops`` and ``host: null``."""
        assert self.read_mapping()["database"] == {"name": "devops", "host": None}

    def test_the_database_section_has_exactly_the_fields_of_database_choice(self) -> None:
        """Check that the ``database`` section has exactly the fields of ``DatabaseChoice``."""
        assert set(self.read_mapping()["database"]) == set(DatabaseChoice.model_fields)

    def test_the_database_section_is_at_its_defaults(self) -> None:
        """Check that the ``database`` section validates to the defaults of ``DatabaseChoice``."""
        assert DatabaseChoice.model_validate(self.read_mapping()["database"]) == DatabaseChoice()

    def test_devops_config_loads_the_database_section(self) -> None:
        """Check that the ``database`` of the loaded ``DevOpsConfig`` is the default ``DatabaseChoice``."""
        assert DevOpsConfig.model_validate(self.read_mapping()).database == DatabaseChoice()

    def test_the_file_holds_no_store_section(self) -> None:
        """Check that the file has no ``store`` section."""
        assert "store" not in self.read_mapping()

    def test_the_file_holds_no_path_below_the_data_folder(self) -> None:
        """Check that the text of the file holds no path below ``data/``."""
        assert "data/" not in self.CONF_FILE.read_text(encoding="utf-8")

    def test_the_file_holds_no_user_and_no_password_key(self) -> None:
        """Check that the ``database`` section holds no user, no port, no pool setting and no password key."""
        keys = set(self.read_mapping()["database"])
        assert not [key for key in keys if "user" in key or "password" in key or "port" in key or "pool" in key]

    def test_the_file_writes_out_every_budgets_default(self) -> None:
        """Check that the ``budgets`` section holds a warning threshold of 80 and no turn limit."""
        assert self.read_mapping()["budgets"] == {
            "warning_thresholds_pct": [80],
            "turn_limits": {},
            "default_turn_limit": None,
        }

    def test_the_file_writes_out_the_quality_default(self) -> None:
        """Check that the ``quality`` section holds a minimum of 10 runs."""
        assert self.read_mapping()["quality"] == {"min_runs": 10}

    def test_devops_config_loads_the_budgets_and_quality_sections(self) -> None:
        """Check that the loaded configuration has the default ``budgets`` and ``quality`` sections."""
        config = DevOpsConfig.model_validate(self.read_mapping())
        assert config.budgets == BudgetsConfig()
        assert config.quality == QualityConfig()
