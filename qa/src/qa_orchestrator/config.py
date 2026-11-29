from __future__ import annotations

from pathlib import Path
from typing import Dict

import yaml
from pydantic import BaseModel, ConfigDict, Field


class PersonaMissionBudget(BaseModel):
    """The budget of one persona mission (§7.5).

    Attributes:
        max_steps (int): The most steps.
        max_minutes (int): The most minutes.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    max_steps: int = Field(default=120, ge=1)
    max_minutes: int = Field(default=25, ge=1)


class Budgets(BaseModel):
    """The run budgets of ``config/qa.yaml`` (§7.5, DEFAULT values).

    Attributes:
        per_run_usd_soft (float): Warn at this API-equivalent spend.
        per_run_usd_hard (float): Stop EXPLORE and FEATURE_REQUESTS at this spend.
        persona_mission (PersonaMissionBudget): The budget of one mission.
        missions_per_persona_per_milestone (int): New-feature missions per persona and milestone.
        parallel_persona_agents (int): Persona agents at once.
        compile_retries (int): Retries of the scenario compiler.
        triage_reproductions (int): Reproductions of a failure in triage.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    per_run_usd_soft: float = Field(default=150, ge=0)
    per_run_usd_hard: float = Field(default=300, ge=0)
    persona_mission: PersonaMissionBudget = Field(default_factory=PersonaMissionBudget)
    missions_per_persona_per_milestone: int = Field(default=6, ge=0)
    parallel_persona_agents: int = Field(default=3, ge=1)
    compile_retries: int = Field(default=2, ge=0)
    triage_reproductions: int = Field(default=2, ge=0)


class AgentBudget(BaseModel):
    """The limits of one agent call (§11.5).

    Attributes:
        timeout_s (float): The wall-clock timeout of one attempt.
        token_ceiling (int): The most input, output and cache-write tokens of one attempt, cache reads left out.
        max_turns (int): The most turns, when the agent file names none.
        output_retries (int): How many times an invalid output is retried with its errors.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    timeout_s: float = Field(default=1800, gt=0)
    token_ceiling: int = Field(default=2_000_000, ge=1)
    max_turns: int = Field(default=100, ge=1)
    output_retries: int = Field(default=1, ge=0, le=1)


class AgentsConfig(BaseModel):
    """The agent limits of ``config/qa.yaml``: a default, and overrides by agent name.

    Attributes:
        default (AgentBudget): The limits of every agent.
        overrides (Dict[str, AgentBudget]): The limits of the agents that need others.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    default: AgentBudget = Field(default_factory=AgentBudget)
    overrides: Dict[str, AgentBudget] = Field(default_factory=dict)

    def for_agent(self, name: str) -> AgentBudget:
        """Return the limits of one agent.

        Args:
            name (str): The agent's name.

        Returns:
            AgentBudget: Its override, or the default.
        """
        return self.overrides.get(name, self.default)


class QaConfig(BaseModel):
    """The fleet's configuration, ``config/qa.yaml``.

    Attributes:
        budgets (Budgets): The run budgets.
        agents (AgentsConfig): The agent limits.

    Notes:
        Later tickets add their sections (caps, freshness, the support menu's spec IDs, the blocking policy). An
        unknown key is an error, so that a misspelt limit can't fall back to its default unnoticed.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    budgets: Budgets = Field(default_factory=Budgets)
    agents: AgentsConfig = Field(default_factory=AgentsConfig)

    @classmethod
    def load(cls, path: Path) -> QaConfig:
        """Read the configuration from a YAML file.

        Args:
            path (Path): The file, such as ``qa/config/qa.yaml``.

        Returns:
            QaConfig: The configuration.
        """
        loaded = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        return cls.model_validate(loaded)
