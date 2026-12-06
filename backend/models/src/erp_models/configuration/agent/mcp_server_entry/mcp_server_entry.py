from __future__ import annotations

# Standard library imports
from typing import ClassVar, Dict, Tuple
from urllib.parse import urlparse

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.configuration.agent.mcp_server_entry.exceptions.mcp_server_entry_exceptions import (
    SEMcpServerEntryInvalidHeaders,
    SEMcpServerEntryInvalidType,
    SEMcpServerEntryInvalidUrl,
)


class McpServerEntry(BaseModel):
    """One MCP server of the file ``claude --mcp-config`` reads, here the one that serves a masked copy (E-F25-07).

    Attributes:
        type (str): The transport of the server, always ``http``.
        url (str): The address of the server, in ``http`` or ``https``.
        headers (Dict[str, str]): The headers sent with each call.
        TYPE_HTTP (str): The only transport allowed.
        URL_SCHEMES (Tuple[str, ...]): The schemes an address may have.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    TYPE_HTTP: ClassVar[str] = "http"
    URL_SCHEMES: ClassVar[Tuple[str, ...]] = ("http", "https")

    type: str = Field(description="The transport of the server, always http.")
    url: str = Field(description="The address of the server, in http or https.")
    headers: Dict[str, str] = Field(default_factory=dict, description="The headers sent with each call.")

    ##############
    # Validators #
    ##############

    @field_validator("type", mode="before")
    def validate_type(cls, value: JsonValue) -> JsonValue:
        """Validate ``type``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The transport.

        Raises:
            SEMcpServerEntryInvalidType: When it is not ``http``.
        """
        if value != cls.TYPE_HTTP:
            raise SEMcpServerEntryInvalidType(
                f"Invalid type: {value!r}. "  # noqa: E501
                f"Must be {cls.TYPE_HTTP!r}."
            )
        return value

    @field_validator("url", mode="before")
    def validate_url(cls, value: JsonValue) -> JsonValue:
        """Validate ``url``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped address.

        Raises:
            SEMcpServerEntryInvalidUrl: When it is not an ``http`` or ``https`` address with a host.
        """
        if isinstance(value, str):
            parsed = urlparse(value.strip())
            if parsed.scheme in cls.URL_SCHEMES and parsed.netloc:
                return value.strip()
        raise SEMcpServerEntryInvalidUrl(
            f"Invalid url: {value!r}. "  # noqa: E501
            f"Must be an address with a host, in {list(cls.URL_SCHEMES)}."
        )

    @field_validator("headers", mode="before")
    def validate_headers(cls, value: JsonValue) -> JsonValue:
        """Validate ``headers``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The headers, or an empty dictionary when none is given.

        Raises:
            SEMcpServerEntryInvalidHeaders: When it is not a dictionary of non-empty names to texts.
        """
        if value is None:
            return {}
        if not isinstance(value, dict) or not all(
            isinstance(name, str) and name.strip() and isinstance(item, str) for name, item in value.items()
        ):
            raise SEMcpServerEntryInvalidHeaders(
                f"Invalid headers: {value!r}. "  # noqa: E501
                "Must be a dictionary of non-empty names to texts."
            )
        return value
