from __future__ import annotations

import json

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.configuration.agent.mcp_config.exceptions.mcp_config_exceptions import (
    SEInvalidMcpConfigException,
    SEMcpConfigInvalidMcpServers,
)
from erp_models.configuration.agent.mcp_config.mcp_config import McpConfig
from erp_models.configuration.agent.mcp_server_entry.mcp_server_entry import McpServerEntry


class TestMcpConfig:
    ENTRY = {"type": "http", "url": "http://testserver/mcp/", "headers": {"X-SimpleERP-Run": "run-1"}}

    def test_defaults(self) -> None:
        assert McpConfig.model_validate({}).mcp_servers == {}

    def test_full_valid_construction(self) -> None:
        config = McpConfig.model_validate({"mcpServers": {"simpleerp-copy": self.ENTRY}})
        assert config.mcp_servers == {"simpleerp-copy": McpServerEntry.model_validate(self.ENTRY)}

    def test_none_becomes_the_default(self) -> None:
        assert McpConfig.model_validate({"mcpServers": None}).mcp_servers == {}

    @pytest.mark.parametrize(
        "value", ["simpleerp-copy", 1, True, ["a"], {"": ENTRY}, {"simpleerp-copy": "http://testserver/mcp/"}]
    )
    def test_rejects_bad_values(self, value: JsonValue) -> None:
        with pytest.raises(SEMcpConfigInvalidMcpServers):
            McpConfig.model_validate({"mcpServers": value})

    def test_the_field_error_belongs_to_the_model_exception_family(self) -> None:
        assert issubclass(SEMcpConfigInvalidMcpServers, SEInvalidMcpConfigException)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            McpConfig.model_validate({"mcpServers": {}, "extra": 1})

    def test_it_serialises_under_the_alias_claude_reads(self) -> None:
        config = McpConfig.model_validate({"mcpServers": {"simpleerp-copy": self.ENTRY}})
        assert json.loads(config.model_dump_json(by_alias=True)) == {"mcpServers": {"simpleerp-copy": self.ENTRY}}
        assert "mcpServers" in config.model_dump(mode="json", by_alias=True)

    def test_round_trip(self) -> None:
        config = McpConfig.model_validate({"mcpServers": {"simpleerp-copy": self.ENTRY}})
        assert McpConfig.model_validate(config.model_dump(mode="json", by_alias=True)) == config
        assert McpConfig.model_validate_json(config.model_dump_json(by_alias=True)) == config
