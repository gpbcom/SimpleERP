from __future__ import annotations

# Standard library imports
from pathlib import Path
from typing import Dict

# Third-party imports
import pytest
import yaml
from pydantic import JsonValue

# First-party imports
from erp_models.configuration.github.app_config.app_config import GithubAppConfig
from erp_models.configuration.platform.devops_config.devops_config import DevOpsConfig
from erp_models.configuration.request.intake_config.intake_config import IntakeConfig


class TestIntakeSections:
    CONF_FILE = Path(__file__).resolve().parents[2] / "conf" / "app.yaml"

    def read_mapping(self) -> Dict[str, Dict[str, JsonValue]]:
        content = yaml.safe_load(self.CONF_FILE.read_text(encoding="utf-8"))
        return content or {}

    @pytest.mark.parametrize("section", ["intake", "github"])
    def test_the_file_holds_the_section(self, section: str) -> None:
        assert isinstance(self.read_mapping().get(section), dict)

    def test_the_intake_section_writes_out_every_field(self) -> None:
        assert set(self.read_mapping()["intake"]) == set(IntakeConfig.model_fields)

    def test_the_github_section_writes_out_every_field(self) -> None:
        assert set(self.read_mapping()["github"]) == set(GithubAppConfig.model_fields)

    def test_the_intake_section_is_at_its_defaults(self) -> None:
        assert IntakeConfig.model_validate(self.read_mapping()["intake"]) == IntakeConfig()

    def test_the_github_section_is_at_its_defaults(self) -> None:
        assert GithubAppConfig.model_validate(self.read_mapping()["github"]) == GithubAppConfig()

    def test_the_app_and_installation_ids_are_written_as_null(self) -> None:
        github = self.read_mapping()["github"]
        assert "app_id" in github
        assert github["app_id"] is None
        assert "installation_id" in github
        assert github["installation_id"] is None

    def test_the_whole_file_loads_into_the_root_configuration(self) -> None:
        config = DevOpsConfig.model_validate(self.read_mapping())
        assert config.intake == IntakeConfig()
        assert config.github == GithubAppConfig()
