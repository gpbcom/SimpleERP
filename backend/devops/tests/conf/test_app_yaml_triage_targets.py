from __future__ import annotations

from pathlib import Path
from typing import Dict

import pytest
import yaml
from pydantic import JsonValue

from erp_models.configuration.platform.devops_config.devops_config import DevOpsConfig
from erp_models.configuration.request.triage_targets_config.triage_targets_config import TriageTargetsConfig


class TestAppYamlTriageTargets:
    CONF_FILE = Path(__file__).resolve().parents[2] / "conf" / "app.yaml"
    SEVERITIES = ("critical", "high", "normal", "low")
    TARGET_FIELDS = {"acknowledge_within_h", "resolve_within_h", "resolve_at_next_release"}

    def read_mapping(self, path: Path) -> Dict[str, Dict[str, Dict[str, JsonValue]]]:
        content = yaml.safe_load(path.read_text(encoding="utf-8"))
        return content or {}

    def test_the_file_has_a_triage_targets_section(self) -> None:
        assert "triage_targets" in self.read_mapping(self.CONF_FILE)

    def test_the_section_writes_the_four_severities(self) -> None:
        section = self.read_mapping(self.CONF_FILE)["triage_targets"]
        assert set(section) == set(self.SEVERITIES)

    @pytest.mark.parametrize("severity", SEVERITIES)
    def test_every_field_of_each_severity_is_written_out(self, severity: str) -> None:
        section = self.read_mapping(self.CONF_FILE)["triage_targets"]
        assert set(section[severity]) == self.TARGET_FIELDS

    def test_the_file_loads_the_default_targets(self) -> None:
        config = DevOpsConfig.model_validate(self.read_mapping(self.CONF_FILE))
        assert config.triage_targets == TriageTargetsConfig()

    @pytest.mark.parametrize(
        ("severity", "acknowledge_within_h", "resolve_within_h", "resolve_at_next_release"),
        [
            ("critical", 4, 48, False),
            ("high", 24, 240, False),
            ("normal", 120, None, True),
            ("low", None, None, True),
        ],
    )
    def test_the_file_writes_the_targets_of_the_business_rule(
        self,
        severity: str,
        acknowledge_within_h: JsonValue,
        resolve_within_h: JsonValue,
        resolve_at_next_release: bool,
    ) -> None:
        written = self.read_mapping(self.CONF_FILE)["triage_targets"][severity]
        assert written == {
            "acknowledge_within_h": acknowledge_within_h,
            "resolve_within_h": resolve_within_h,
            "resolve_at_next_release": resolve_at_next_release,
        }

    def test_a_value_changed_in_the_file_is_the_value_loaded(self, tmp_path: Path) -> None:
        content = self.read_mapping(self.CONF_FILE)
        content["triage_targets"]["critical"]["acknowledge_within_h"] = 2
        copy = tmp_path / "app.yaml"
        copy.write_text(yaml.safe_dump(content), encoding="utf-8")
        config = DevOpsConfig.model_validate(self.read_mapping(copy))
        assert config.triage_targets.critical.acknowledge_within_h == 2
        assert config.triage_targets.high == TriageTargetsConfig().high
