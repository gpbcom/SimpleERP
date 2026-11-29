from __future__ import annotations

import re
from collections.abc import Mapping
from pathlib import Path
from typing import ClassVar, Dict, FrozenSet, List, Literal, Optional, Tuple, Union

import yaml
from pydantic import BaseModel, ConfigDict, Field, JsonValue, ValidationError

Effort = Literal["low", "medium", "high", "xhigh", "max"]
PermissionMode = Literal["default", "acceptEdits", "plan", "bypassPermissions", "dontAsk", "auto"]


class SEAgentFileError(ValueError):
    """Raised when an agent definition file can't be read: no frontmatter, bad YAML or an invalid field."""


class SEAgentPlaceholderMissing(KeyError):
    """Raised when an agent's prompt names a placeholder the run context does not fill."""


class AgentSpec(BaseModel):
    """One agent definition of ``.claude/agents/<name>.md``, the Claude Code subagent format (§11.3).

    Attributes:
        PLACEHOLDER (re.Pattern[str]): A placeholder of the body, ``{persona_id}`` or ``{persona.name}``.
        name (str): The agent's name, the file's stem.
        description (str): When the agent is used.
        tools (List[str]): The tools it may use, such as ``Read`` or ``mcp__playwright__*``.
        disallowed_tools (List[str]): The tools it may not use.
        model (str): The model ID, such as ``claude-sonnet-5-5``.
        effort (Optional[str]): The reasoning effort.
        mcp_servers (List[Union[str, Dict[str, JsonValue]]]): The MCP servers it needs, by name or inline.
        max_turns (Optional[int]): The most turns a call may take.
        permission_mode (Optional[str]): The Claude Code permission mode.
        body (str): The system prompt, with its placeholders.
        path (Optional[Path]): The file it was read from.

    Notes:
        - The frontmatter keys are those of Claude Code (``maxTurns``, ``mcpServers``, ``permissionMode``,
          ``disallowedTools``), checked against the Claude Code 2.1.325 bundled with claude-agent-sdk 0.2.182. An
          unknown key is an error, so that a typo can't silently drop a limit.
        - ``tools`` may be written as a list or as a comma-separated string, as Claude Code allows.
    """

    model_config = ConfigDict(extra="forbid", frozen=True, populate_by_name=True)

    PLACEHOLDER: ClassVar[re.Pattern[str]] = re.compile(r"\{([a-z_][a-z0-9_]*(?:\.[a-z_][a-z0-9_]*)*)\}")

    name: str = Field(pattern=r"^[a-z][a-z0-9-]*$")
    description: str = Field(min_length=1)
    tools: List[str] = Field(default_factory=list)
    disallowed_tools: List[str] = Field(default_factory=list, alias="disallowedTools")
    model: str = Field(min_length=1)
    effort: Optional[Effort] = None
    mcp_servers: List[Union[str, Dict[str, JsonValue]]] = Field(default_factory=list, alias="mcpServers")
    max_turns: Optional[int] = Field(default=None, alias="maxTurns", ge=1)
    permission_mode: Optional[PermissionMode] = Field(default=None, alias="permissionMode")
    body: str
    path: Optional[Path] = None

    def placeholders(self) -> List[str]:
        """Return the placeholders of the body, each once, in order of first use."""
        return list(dict.fromkeys(self.PLACEHOLDER.findall(self.body)))

    def mcp_server_names(self) -> List[str]:
        """Return the names of the MCP servers the agent needs."""
        names: List[str] = []
        for server in self.mcp_servers:
            names.extend([server] if isinstance(server, str) else [str(key) for key in server])
        return names

    def _lookup(self, values: Mapping[str, object], dotted: str) -> object:
        """Return the value of one dotted placeholder, through mappings and attributes."""
        current: object = values
        for part in dotted.split("."):
            if isinstance(current, Mapping) and part in current:
                current = current[part]
            elif not isinstance(current, Mapping) and hasattr(current, part):
                current = getattr(current, part)
            else:
                raise SEAgentPlaceholderMissing(dotted)
        return current

    def render_prompt(self, values: Mapping[str, object]) -> str:
        """Return the body with every placeholder filled.

        Args:
            values (Mapping[str, object]): The values, such as ``{"run_id": ..., "persona": {"name": ...}}``.

        Returns:
            str: The system prompt.

        Raises:
            SEAgentPlaceholderMissing: When a placeholder has no value, naming every one missing.
        """
        missing: List[str] = []
        for placeholder in self.placeholders():
            try:
                self._lookup(values, placeholder)
            except SEAgentPlaceholderMissing:
                missing.append(placeholder)
        if missing:
            raise SEAgentPlaceholderMissing(
                f"Agent {self.name} needs a value for {', '.join(missing)}. Give it in the run context."
            )
        return self.PLACEHOLDER.sub(lambda match: str(self._lookup(values, match.group(1))), self.body)


class AgentFileReader:
    """Read the agent definitions of a ``.claude/agents/`` folder.

    Attributes:
        KNOWN_KEYS (FrozenSet[str]): The frontmatter keys an agent file may hold.
        IGNORED_KEYS (FrozenSet[str]): Claude Code keys the orchestrator does not use, accepted and left out.
        agents_dir (Path): The folder of the agent files.
    """

    KNOWN_KEYS: ClassVar[FrozenSet[str]] = frozenset(
        {
            "name",
            "description",
            "tools",
            "disallowedTools",
            "model",
            "effort",
            "mcpServers",
            "maxTurns",
            "permissionMode",
        }
    )
    IGNORED_KEYS: ClassVar[FrozenSet[str]] = frozenset(
        {"color", "skills", "memory", "background", "initialPrompt", "hooks", "isolation"}
    )

    def __init__(self, agents_dir: Path) -> None:
        """Create the reader of one folder.

        Args:
            agents_dir (Path): The folder, such as ``qa/.claude/agents``.
        """
        self.agents_dir = agents_dir

    def _split(self, text: str, path: Path) -> Tuple[Dict[str, JsonValue], str]:
        """Split an agent file into its frontmatter mapping and its body."""
        lines = text.split("\n")
        if not lines or lines[0].strip() != "---":
            raise SEAgentFileError(f"{path.name}: no frontmatter. The file must start with a '---' line.")
        try:
            end = next(index for index in range(1, len(lines)) if lines[index].strip() == "---")
        except StopIteration as error:
            raise SEAgentFileError(f"{path.name}: the frontmatter has no closing '---' line.") from error
        try:
            front = yaml.safe_load("\n".join(lines[1:end])) or {}
        except yaml.YAMLError as error:
            raise SEAgentFileError(f"{path.name}: the frontmatter is not valid YAML: {error}") from error
        if not isinstance(front, dict):
            raise SEAgentFileError(f"{path.name}: the frontmatter is not a mapping.")
        return front, "\n".join(lines[end + 1 :]).strip("\n") + "\n"

    def parse(self, path: Path) -> AgentSpec:
        """Read one agent file.

        Args:
            path (Path): The file.

        Returns:
            AgentSpec: The agent.

        Raises:
            SEAgentFileError: When the file has no frontmatter, an unknown key, or an invalid field.
        """
        front, body = self._split(path.read_text(encoding="utf-8"), path)
        unknown = sorted(set(front) - self.KNOWN_KEYS - self.IGNORED_KEYS)
        if unknown:
            raise SEAgentFileError(f"{path.name}: unknown frontmatter key {unknown[0]!r}.")
        fields = {key: value for key, value in front.items() if key in self.KNOWN_KEYS}
        tools = fields.get("tools")
        if isinstance(tools, str):
            fields["tools"] = [tool.strip() for tool in tools.split(",") if tool.strip()]
        if fields.get("name") != path.stem:
            raise SEAgentFileError(f"{path.name}: the name {fields.get('name')!r} is not the file's name.")
        try:
            return AgentSpec.model_validate({**fields, "body": body, "path": path})
        except ValidationError as error:
            first = error.errors()[0]
            where = ".".join(str(part) for part in first["loc"])
            raise SEAgentFileError(f"{path.name}: invalid {where}: {first['msg']}.") from error

    def load(self, name: str) -> AgentSpec:
        """Read the agent of one name.

        Args:
            name (str): The agent's name, such as ``triager``.

        Returns:
            AgentSpec: The agent.

        Raises:
            SEAgentFileError: When no file has that name, or it can't be read.
        """
        path = self.agents_dir / f"{name}.md"
        if not path.is_file():
            raise SEAgentFileError(f"No agent named {name!r}: {path} does not exist.")
        return self.parse(path)

    def load_all(self) -> Dict[str, AgentSpec]:
        """Read every agent of the folder, by name."""
        return {path.stem: self.parse(path) for path in sorted(self.agents_dir.glob("*.md"))}


def load_agent(name: str, agents_dir: Path) -> AgentSpec:
    """Read one agent definition, as the orchestrator does before calling it (§11.4).

    Args:
        name (str): The agent's name.
        agents_dir (Path): The folder of the agent files.

    Returns:
        AgentSpec: The agent.
    """
    return AgentFileReader(agents_dir).load(name)
