from __future__ import annotations

import json
import re
from typing import Dict, List

import pytest
from pydantic import JsonValue

from tests.ci.workflows.helpers import ROOT

AGENTS = ROOT / ".github" / "prompts" / "bugs"


class TestBugAgents:
    def load(self, name: str) -> Dict[str, JsonValue]:
        data = json.loads((AGENTS / name).read_text(encoding="utf-8"))
        assert isinstance(data, dict)
        return data

    def prose(self, name: str) -> str:
        return (AGENTS / name).read_text(encoding="utf-8")

    def property_of(self, schema: Dict[str, JsonValue], name: str) -> Dict[str, JsonValue]:
        properties = schema["properties"]
        assert isinstance(properties, dict)
        value = properties[name]
        assert isinstance(value, dict)
        return value

    def test_the_mcp_config_holds_exactly_the_masked_copy_server(self) -> None:
        servers = self.load("masked-copy.mcp.json")["mcpServers"]
        assert isinstance(servers, dict)
        assert list(servers) == ["masked-copy"]

    def test_the_masked_copy_address_comes_from_an_environment_variable(self) -> None:
        text = self.prose("masked-copy.mcp.json")
        assert re.search(r"\$\{[A-Za-z_][A-Za-z0-9_]*\}", text)
        assert not re.search(r"://(?!\$\{)", text)

    @pytest.mark.parametrize("name", ["reproduction.schema.json", "cause.schema.json"])
    def test_a_result_schema_is_an_object_schema(self, name: str) -> None:
        assert self.load(name)["type"] == "object"

    def test_the_reproduction_schema_requires_outcome_steps_and_evidence(self) -> None:
        required = self.load("reproduction.schema.json")["required"]
        assert isinstance(required, list)
        assert {"outcome", "steps", "evidence"} <= set(required)

    def test_the_reproduction_outcome_is_one_of_three_values(self) -> None:
        outcome = self.property_of(self.load("reproduction.schema.json"), "outcome")
        values = outcome["enum"]
        assert isinstance(values, list)
        assert sorted(str(v) for v in values) == ["excluded_health_data", "not_reproduced", "reproduced"]

    @pytest.mark.parametrize("field", ["steps", "evidence"])
    def test_the_reproduction_steps_and_evidence_are_arrays_of_strings(self, field: str) -> None:
        prop = self.property_of(self.load("reproduction.schema.json"), field)
        assert prop["type"] == "array"
        assert prop["items"] == {"type": "string"}

    def test_the_cause_schema_requires_status_causes_and_specs(self) -> None:
        required = self.load("cause.schema.json")["required"]
        assert isinstance(required, list)
        assert {"status", "causes", "specs"} <= set(required)

    def test_the_cause_status_is_found_or_unknown(self) -> None:
        status = self.property_of(self.load("cause.schema.json"), "status")
        values = status["enum"]
        assert isinstance(values, list)
        assert sorted(str(v) for v in values) == ["found", "unknown"]

    def test_each_cause_requires_a_path_a_line_and_an_explanation(self) -> None:
        causes = self.property_of(self.load("cause.schema.json"), "causes")
        assert causes["type"] == "array"
        item = causes["items"]
        assert isinstance(item, dict)
        required = item["required"]
        assert isinstance(required, list)
        assert {"path", "line", "explanation"} <= set(required)
        properties = item["properties"]
        assert isinstance(properties, dict)
        expected = {"path": "string", "line": "integer", "explanation": "string"}
        for key, kind in expected.items():
            assert properties[key] == {"type": kind} or (
                isinstance(properties[key], dict) and properties[key]["type"] == kind
            )

    def test_the_cause_specs_are_an_array_of_strings(self) -> None:
        specs = self.property_of(self.load("cause.schema.json"), "specs")
        assert specs["type"] == "array"
        assert specs["items"] == {"type": "string"}

    @pytest.mark.parametrize("name", ["reproduce.md", "root-cause.md"])
    def test_a_prompt_is_not_empty(self, name: str) -> None:
        assert self.prose(name).strip()

    @pytest.mark.parametrize("name", ["reproduce.md", "root-cause.md"])
    def test_the_request_comes_last_in_a_fenced_block_called_untrusted(self, name: str) -> None:
        text = self.prose(name)
        assert text.count("{{REQUEST}}") == 1
        before, after = text.split("{{REQUEST}}")
        assert before.count("```") % 2 == 1
        assert "```" in after
        sections: List[str] = re.split(r"^#{1,6} ", before, flags=re.MULTILINE)
        last = sections[-1].lower()
        assert "untrusted" in last
        assert "data" in last
        assert not re.search(r"^#{1,6} ", after, flags=re.MULTILINE)

    @pytest.mark.parametrize("marker", ["masked-copy", "read only", "steps", "evidence", "excluded_health_data"])
    def test_the_reproduce_prompt_carries_its_markers(self, marker: str) -> None:
        assert marker in self.prose("reproduce.md").lower().replace("read-only", "read only")

    @pytest.mark.parametrize("marker", ["specification", "path", "line"])
    def test_the_root_cause_prompt_carries_its_markers(self, marker: str) -> None:
        assert marker in self.prose("root-cause.md").lower()

    def test_the_reproduce_prompt_names_the_company_of_the_run_outside_the_request(self) -> None:
        text = self.prose("reproduce.md")
        assert "{{COMPANY}}" in text
        assert "company_id" in text
        assert text.index("{{COMPANY}}") < text.index("{{REQUEST}}")
        assert text.split("{{REQUEST}}")[0].count("```") % 2 == 1
        assert text.split("```text")[0].count("{{COMPANY}}") >= 1
