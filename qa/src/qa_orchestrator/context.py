from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path
from typing import Dict, Optional

from claude_agent_sdk.types import McpServerConfig

from qa_orchestrator.agentfile import AgentFileReader, AgentSpec
from qa_orchestrator.config import QaConfig


class RunContext:
    """What an agent call needs to know about the run it belongs to (§1.6, §11.4).

    Attributes:
        root (Path): The QA root.
        run_id (str): The run, such as ``P3-7c21e0a94b1f-a1``.
        step (str): The step that calls the agents, such as ``EXPLORE``.
        config (QaConfig): The fleet's configuration.
        values (Dict[str, object]): The values of the agents' placeholders, beside ``run_id`` and ``step``.
        mcp_servers (Dict[str, McpServerConfig]): The MCP servers the agents may name, by name.
        reader (AgentFileReader): Reads ``.claude/agents/``.

    Notes:
        The pipeline (QA-032) builds one per step. Each agent call works in its own folder,
        ``runs/<run-id>/agents/<agent>/<n>/``, numbered from 1, so that two calls never share their files.
    """

    def __init__(
        self,
        root: Path,
        run_id: str,
        step: str = "adhoc",
        config: Optional[QaConfig] = None,
        values: Optional[Mapping[str, object]] = None,
        mcp_servers: Optional[Mapping[str, McpServerConfig]] = None,
    ) -> None:
        """Create the context of one run step.

        Args:
            root (Path): The QA root.
            run_id (str): The run.
            step (str): The step.
            config (Optional[QaConfig]): The configuration; ``config/qa.yaml`` of the root by default.
            values (Optional[Mapping[str, object]]): The placeholder values.
            mcp_servers (Optional[Mapping[str, McpServerConfig]]): The MCP servers, by name.
        """
        self.root = root
        self.run_id = run_id
        self.step = step
        self.config = config if config else QaConfig.load(root / "config" / "qa.yaml")
        self.values: Dict[str, object] = dict(values) if values else {}
        self.mcp_servers: Dict[str, McpServerConfig] = dict(mcp_servers) if mcp_servers else {}
        self.reader = AgentFileReader(root / ".claude" / "agents")

    @property
    def run_dir(self) -> Path:
        """The run's folder, ``runs/<run-id>/``."""
        return self.root / "runs" / self.run_id

    def load_agent(self, name: str) -> AgentSpec:
        """Read one agent definition.

        Args:
            name (str): The agent's name.

        Returns:
            AgentSpec: The agent.
        """
        return self.reader.load(name)

    def agent_dir(self, name: str) -> Path:
        """Create the folder of a new call of one agent, ``runs/<run-id>/agents/<agent>/<n>/``.

        Args:
            name (str): The agent's name.

        Returns:
            Path: The new folder, numbered one above the highest so far.
        """
        parent = self.run_dir / "agents" / name
        parent.mkdir(parents=True, exist_ok=True)
        numbers = [int(child.name) for child in parent.iterdir() if child.is_dir() and child.name.isdigit()]
        folder = parent / str(max(numbers, default=0) + 1)
        folder.mkdir()
        return folder

    def placeholder_values(self) -> Dict[str, object]:
        """Return the values an agent's prompt may name: ``run_id``, ``step`` and the context's values."""
        return {"run_id": self.run_id, "step": self.step, **self.values}
