from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, Optional

# First-party imports
from erp_harness.reports.progress.models.transcripts.agent_settings import AgentSettings


class AgentFile:
    """The file of each kind of agent in ``.claude/agents/``: its turn limit and its effort level (TKT-7, TKT-10).

    Attributes:
        AGENTS (Path): The folder of the agent files of this checkout.
        CAPPED (str): How an agent that ended without its result at its turn limit is labelled.
        UNFINISHED (str): How an agent that ended without its result below its turn limit is labelled.
        folder (Path): The folder the agent files are read from.
        settings_read (Dict[str, AgentSettings]): The settings already read, by kind of agent.
        logger (Logger): Logger instance.

    Notes:
        - **An agent that ends without its result has run out of context or reached its ``maxTurns`` limit**, and the
          journal does not say which (L-62, L-80). Its transcript counts its turns: one at the limit of its file is
          labelled capped, apart from the rest.
        - Each file is read once per instance.
        - **The frontmatter is read line by line, never as YAML**: a ``description`` holds colons, which YAML refuses.
    """

    AGENTS: ClassVar[Path] = Path(__file__).resolve().parents[6] / ".claude" / "agents"
    CAPPED: ClassVar[str] = "🧱 capped at {turns} turns"
    UNFINISHED: ClassVar[str] = "ended without its result"

    def __init__(self, folder: Optional[Path] = None, logger: Optional[Logger] = None) -> None:
        """Create the reader.

        Args:
            folder (Optional[Path]): The folder of the agent files. Defaults to ``AGENTS``.
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)
        self.folder = folder if folder else self.AGENTS
        self.settings_read: Dict[str, AgentSettings] = {}

    ############################
    # Internal Helpers Methods #
    ############################

    def _frontmatter(self, agent_type: str) -> Dict[str, str]:
        """Return the frontmatter of an agent's file as text values, none when it has no readable file.

        Args:
            agent_type (str): The kind of agent (``implementer``).

        Returns:
            Dict[str, str]: Each key of the frontmatter with its value as text.
        """
        path = self.folder / f"{agent_type}.md"
        if not agent_type or not path.is_file():
            self.logger.debug("No agent file for the kind %r.", agent_type)
            return {}
        parts = path.read_text(encoding="utf-8").split("---", 2)
        fields: Dict[str, str] = {}
        for line in parts[1].splitlines() if len(parts) == 3 else []:
            key, found, value = line.partition(":")
            if found and key.strip() and not key.startswith(" "):
                fields[key.strip()] = value.strip()
        return fields

    ############################
    # Publicly Exposed Methods #
    ############################

    def settings(self, agent_type: str) -> AgentSettings:
        """Return the turn limit and the effort level an agent's file sets.

        Args:
            agent_type (str): The kind of agent (``implementer``), as its meta file names it.

        Returns:
            AgentSettings: Its ``maxTurns`` and its ``effort``, ``None`` and empty when its file sets none.
        """
        if agent_type not in self.settings_read:
            fields = self._frontmatter(agent_type)
            limit = fields.get("maxTurns", "")
            self.settings_read[agent_type] = AgentSettings(
                int(limit) if limit.isdigit() else None, fields.get("effort", "")
            )
            self.logger.debug("Read the settings of the %r agent: %s.", agent_type, self.settings_read[agent_type])
        return self.settings_read[agent_type]

    def is_capped(self, agent_type: str, turns: int) -> bool:
        """Say whether an agent used every turn its file allows.

        Args:
            agent_type (str): The kind of agent.
            turns (int): The turns its transcript counts.

        Returns:
            bool: True when its file sets ``maxTurns`` and the turns reach it.

        Notes:
            - Runs for every event: its outcome is logged one level up by ``RunReader.read`` and ``ending``.
        """
        limit = self.settings(agent_type).max_turns
        return limit is not None and turns >= limit

    def ending(self, agent_type: str, turns: int) -> str:
        """Return how an agent that ended without its result is labelled: capped at its limit, or unfinished.

        Args:
            agent_type (str): The kind of agent.
            turns (int): The turns its transcript counts.

        Returns:
            str: ``🧱 capped at <turns> turns`` at its ``maxTurns`` limit, else ``ended without its result``.
        """
        capped = self.is_capped(agent_type, turns)
        self.logger.debug(
            "The %r agent ended without its result after %d turns, capped: %s.", agent_type, turns, capped
        )
        return self.CAPPED.format(turns=turns) if capped else self.UNFINISHED
