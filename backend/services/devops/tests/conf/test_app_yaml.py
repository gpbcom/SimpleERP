from __future__ import annotations

from pathlib import Path
from typing import Dict

import yaml

from erp_devops.models.config.devops_config import DevopsConfig


class TestAppYaml:
    CONF_FILE = Path(__file__).resolve().parents[2] / "conf" / "app.yaml"

    def read_mapping(self) -> Dict[str, object]:
        content = yaml.safe_load(self.CONF_FILE.read_text(encoding="utf-8"))
        return content or {}

    def test_the_file_exists_in_the_conf_folder_of_the_service(self) -> None:
        assert self.CONF_FILE.is_file()

    def test_the_file_validates_as_a_devops_config(self) -> None:
        assert isinstance(DevopsConfig.model_validate(self.read_mapping()), DevopsConfig)

    def test_the_file_writes_out_every_default(self) -> None:
        assert DevopsConfig.model_validate(self.read_mapping()) == DevopsConfig()

    def test_the_keys_of_the_file_are_exactly_the_fields_of_the_model(self) -> None:
        assert set(self.read_mapping()) == set(DevopsConfig.model_fields)

    def test_the_file_holds_neither_a_host_nor_a_port(self) -> None:
        keys = set(self.read_mapping())
        assert keys.isdisjoint({"host", "port"})
