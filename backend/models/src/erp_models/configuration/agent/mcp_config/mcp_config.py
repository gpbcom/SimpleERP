from __future__ import annotations

# Standard library imports
from typing import Dict

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.configuration.agent.mcp_config.exceptions.mcp_config_exceptions import SEMcpConfigInvalidMcpServers
from erp_models.configuration.agent.mcp_server_entry.mcp_server_entry import McpServerEntry


class McpConfig(BaseModel):
    """The file ``claude --mcp-config`` reads: the MCP servers a job may call (E-F25-07).

    Attributes:
        mcp_servers (Dict[str, McpServerEntry]): The servers by name, written ``mcpServers`` in the JSON.

    Notes:
        **Dump it with ``by_alias=True``**, or the key is not the one Claude reads.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    mcp_servers: Dict[str, McpServerEntry] = Field(
        default_factory=dict, alias="mcpServers", description="The servers by name."
    )

    ##############
    # Validators #
    ##############

    @field_validator("mcp_servers", mode="before")
    def validate_mcp_servers(cls, value: JsonValue) -> JsonValue:
        """Validate ``mcp_servers``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The servers, or an empty dictionary when none is given.

        Raises:
            SEMcpConfigInvalidMcpServers: When it is not a dictionary of non-empty names to servers.
        """
        if value is None:
            return {}
        if not isinstance(value, dict) or not all(
            isinstance(name, str) and name.strip() and isinstance(item, (dict, McpServerEntry))
            for name, item in value.items()
        ):
            raise SEMcpConfigInvalidMcpServers(
                f"Invalid mcpServers: {value!r}. "  # noqa: E501
                "Must be a dictionary of non-empty names to servers."
            )
        return value
