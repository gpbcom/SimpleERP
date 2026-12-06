from __future__ import annotations

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.configuration.agent.mcp_server_entry.exceptions.mcp_server_entry_exceptions import (
    SEInvalidMcpServerEntryException,
    SEMcpServerEntryInvalidHeaders,
    SEMcpServerEntryInvalidType,
    SEMcpServerEntryInvalidUrl,
)
from erp_models.configuration.agent.mcp_server_entry.mcp_server_entry import McpServerEntry


class TestMcpServerEntry:
    def test_defaults(self) -> None:
        entry = McpServerEntry.model_validate({"type": "http", "url": "http://testserver/mcp/"})
        assert entry.headers == {}

    def test_full_valid_construction(self) -> None:
        entry = McpServerEntry.model_validate(
            {"type": "http", "url": "https://erp.example.org/mcp/", "headers": {"X-SimpleERP-Run": "run-1"}}
        )
        assert (entry.type, entry.url) == ("http", "https://erp.example.org/mcp/")
        assert entry.headers == {"X-SimpleERP-Run": "run-1"}

    def test_none_becomes_the_default(self) -> None:
        entry = McpServerEntry.model_validate({"type": "http", "url": "http://testserver/mcp/", "headers": None})
        assert entry.headers == {}

    @pytest.mark.parametrize("value", ["", "   ", "sse", "HTTP", "stdio", None, 1, True, ["http"]])
    def test_rejects_a_bad_type(self, value: JsonValue) -> None:
        with pytest.raises(SEMcpServerEntryInvalidType):
            McpServerEntry.model_validate({"type": value, "url": "http://testserver/mcp/"})

    @pytest.mark.parametrize(
        "value", ["", "   ", "ftp://host/mcp/", "testserver/mcp/", "file:///etc/passwd", "http://", None, 1, True]
    )
    def test_rejects_a_bad_url(self, value: JsonValue) -> None:
        with pytest.raises(SEMcpServerEntryInvalidUrl):
            McpServerEntry.model_validate({"type": "http", "url": value})

    @pytest.mark.parametrize("value", ["run-1", 1, True, ["a"], {"X-Run": 1}, {"X-Run": None}, {"": "run-1"}])
    def test_rejects_bad_headers(self, value: JsonValue) -> None:
        with pytest.raises(SEMcpServerEntryInvalidHeaders):
            McpServerEntry.model_validate({"type": "http", "url": "http://testserver/mcp/", "headers": value})

    def test_the_field_errors_belong_to_the_model_exception_family(self) -> None:
        for error in (SEMcpServerEntryInvalidType, SEMcpServerEntryInvalidUrl, SEMcpServerEntryInvalidHeaders):
            assert issubclass(error, SEInvalidMcpServerEntryException)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            McpServerEntry.model_validate({"type": "http", "url": "http://testserver/mcp/", "extra": 1})

    def test_round_trip(self) -> None:
        entry = McpServerEntry(type="http", url="http://testserver/mcp/", headers={"X-SimpleERP-Run": "run-1"})
        assert McpServerEntry.model_validate(entry.model_dump(mode="json")) == entry
        assert McpServerEntry.model_validate_json(entry.model_dump_json()) == entry
