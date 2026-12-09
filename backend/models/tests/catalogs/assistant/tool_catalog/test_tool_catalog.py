from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Optional

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.catalogs.assistant.tool.exceptions import SEAssistantToolInvalidName, SEInvalidAssistantToolException
from erp_models.catalogs.assistant.tool.tool import AssistantTool
from erp_models.catalogs.assistant.tool_catalog.exceptions import (
    SEAssistantToolCatalogInvalidExcluded,
    SEAssistantToolCatalogInvalidTools,
    SEAssistantToolCatalogUnreadable,
    SEInvalidAssistantToolCatalogException,
)
from erp_models.catalogs.assistant.tool_catalog.tool_catalog import AssistantToolCatalog
from erp_models.catalogs.yaml_catalog.yaml_catalog import YamlCatalog


class TestAssistantToolCatalog:
    def tool(self, name: str, method: str, path: str, roles: List[str], effect: str) -> Dict[str, JsonValue]:
        return {"name": name, "method": method, "path": path, "roles": list(roles), "effect": effect}

    def tools(self) -> List[JsonValue]:
        return [
            self.tool("get-status", "GET", "/v1/statuses/{id}", ["reader", "admin"], "read"),
            self.tool("create-status", "POST", "/v1/statuses", ["admin"], "write"),
            self.tool("delete-status", "DELETE", "/v1/statuses/{id}", ["owner"], "irreversible"),
        ]

    def valid(self) -> Dict[str, JsonValue]:
        return {"tools": self.tools(), "excluded": ["GET /v1/health"]}

    def write(self, tmp_path: Path, content: str) -> Path:
        path = tmp_path / "assistant-tools.yaml"
        path.write_text(content, encoding="utf-8")
        return path

    def test_it_is_a_yaml_catalog(self) -> None:
        assert issubclass(AssistantToolCatalog, YamlCatalog)
        assert AssistantToolCatalog.UNREADABLE is SEAssistantToolCatalogUnreadable

    def test_defaults(self) -> None:
        with pytest.raises(ValidationError):
            AssistantToolCatalog.model_validate({})

        assert AssistantToolCatalog.model_validate({"tools": self.tools()}).excluded == ()

    def test_full_valid_construction(self) -> None:
        catalog = AssistantToolCatalog.model_validate(self.valid())

        assert [tool.name for tool in catalog.tools] == ["get-status", "create-status", "delete-status"]
        assert all(isinstance(tool, AssistantTool) for tool in catalog.tools)
        assert catalog.excluded == ("GET /v1/health",)

    def test_none_becomes_the_default(self) -> None:
        catalog = AssistantToolCatalog.model_validate({"tools": self.tools(), "excluded": None})

        assert catalog.excluded == ()

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("tools", [], SEAssistantToolCatalogInvalidTools),
            ("tools", "text", SEAssistantToolCatalogInvalidTools),
            ("tools", True, SEAssistantToolCatalogInvalidTools),
            ("excluded", ["get /v1/health"], SEAssistantToolCatalogInvalidExcluded),
            ("excluded", ["GET v1/health"], SEAssistantToolCatalogInvalidExcluded),
            ("excluded", ["GET /v1/a b"], SEAssistantToolCatalogInvalidExcluded),
            ("excluded", [""], SEAssistantToolCatalogInvalidExcluded),
            ("excluded", [True], SEAssistantToolCatalogInvalidExcluded),
            ("excluded", "GET /v1/health", SEAssistantToolCatalogInvalidExcluded),
            ("excluded", ["GET /v1/health", "GET /v1/health"], SEAssistantToolCatalogInvalidExcluded),
            ("excluded", ["GET /v1/statuses/{id}"], SEAssistantToolCatalogInvalidExcluded),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: type) -> None:
        with pytest.raises(error):
            AssistantToolCatalog.model_validate({**self.valid(), field: value})

    def test_a_duplicate_name_is_refused(self) -> None:
        tools = [self.tool("get-status", "GET", "/v1/a", ["admin"], "read")]
        tools.append(self.tool("get-status", "GET", "/v1/b", ["admin"], "read"))

        with pytest.raises(SEAssistantToolCatalogInvalidTools):
            AssistantToolCatalog.model_validate({"tools": tools})

    def test_a_duplicate_operation_is_refused(self) -> None:
        tools = [self.tool("get-a", "GET", "/v1/a", ["admin"], "read")]
        tools.append(self.tool("get-b", "get", "/v1/a", ["admin"], "read"))

        with pytest.raises(SEAssistantToolCatalogInvalidTools):
            AssistantToolCatalog.model_validate({"tools": tools})

    def test_an_invalid_tool_raises_its_own_exception(self) -> None:
        tools = [self.tool("Bad_Name", "GET", "/v1/a", ["admin"], "read")]

        with pytest.raises(SEAssistantToolInvalidName) as caught:
            AssistantToolCatalog.model_validate({"tools": tools})

        assert isinstance(caught.value, SEInvalidAssistantToolException)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            AssistantToolCatalog.model_validate({**self.valid(), "unknown": 1})

    @pytest.mark.parametrize(
        "error",
        [
            SEAssistantToolCatalogInvalidExcluded,
            SEAssistantToolCatalogInvalidTools,
            SEAssistantToolCatalogUnreadable,
        ],
    )
    def test_the_exceptions_share_the_model_base(self, error: type) -> None:
        assert issubclass(error, SEInvalidAssistantToolCatalogException)

    def test_round_trip(self) -> None:
        catalog = AssistantToolCatalog.model_validate(self.valid())

        assert AssistantToolCatalog.model_validate(catalog.model_dump()) == catalog

    def test_a_valid_file_loads(self, tmp_path: Path) -> None:
        content = (
            "tools:\n"
            "  - name: get-status\n"
            "    method: get\n"
            "    path: /v1/statuses/{id}\n"
            "    roles: [reader]\n"
            "    effect: read\n"
            "excluded:\n"
            "  - GET /v1/health\n"
        )

        catalog = AssistantToolCatalog.load(self.write(tmp_path, content))

        assert catalog.tools[0].operation == "GET /v1/statuses/{id}"
        assert catalog.excluded == ("GET /v1/health",)

    def test_a_missing_file_is_unreadable(self, tmp_path: Path) -> None:
        with pytest.raises(SEAssistantToolCatalogUnreadable):
            AssistantToolCatalog.load(tmp_path / "absent.yaml")

    @pytest.mark.parametrize("content", ["tools: [unclosed\n", "- a\n- b\n", "just text\n"])
    def test_a_malformed_file_is_unreadable(self, tmp_path: Path, content: str) -> None:
        with pytest.raises(SEAssistantToolCatalogUnreadable):
            AssistantToolCatalog.load(self.write(tmp_path, content))

    def test_tool_returns_the_tool_of_that_name(self) -> None:
        catalog = AssistantToolCatalog.model_validate(self.valid())

        found = catalog.tool("create-status")

        assert found is not None
        assert found.operation == "POST /v1/statuses"

    def test_tool_returns_none_for_an_unknown_name(self) -> None:
        assert AssistantToolCatalog.model_validate(self.valid()).tool("nothing") is None

    @pytest.mark.parametrize(
        ("role", "names"),
        [
            ("admin", ["get-status", "create-status"]),
            ("reader", ["get-status"]),
            ("owner", ["delete-status"]),
            ("stranger", []),
            (None, []),
        ],
    )
    def test_tools_for_keeps_the_catalogue_order(self, role: Optional[str], names: List[str]) -> None:
        catalog = AssistantToolCatalog.model_validate(self.valid())

        assert [tool.name for tool in catalog.tools_for(role)] == names
