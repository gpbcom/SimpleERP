from __future__ import annotations

# Standard library imports
from abc import abstractmethod
from typing import Sequence

# Third-party imports
from mcp.types import ContentBlock

# First-party imports
from erp_devops.api.mounted_app.mounted_app import MountedApp
from erp_models.schema.requests.assistant.tool_arguments import McpToolArguments


class McpServer(MountedApp):
    """An MCP server mounted on the FastAPI application.

    Notes:
        - A subclass answers a tool call through ``call_tool``.
    """

    ############################
    # Publicly Exposed Methods #
    ############################

    @abstractmethod
    async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]:
        """Run one tool and return its content.

        Args:
            name (str): The tool called.
            arguments (McpToolArguments): The arguments of the call.

        Returns:
            Sequence[ContentBlock]: The content of the answer.
        """
