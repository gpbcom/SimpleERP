from __future__ import annotations

from typing import Dict, List, Literal, Optional

from pydantic import Field

from qa_orchestrator.contracts.common import (
    ContractModel,
    Milestone,
    OpenContractModel,
    PersonaId,
    RunId,
    SchemaVersion,
    Timestamp,
)


class BlockingGap(OpenContractModel):
    """What keeps a persona from a better verdict (§10.6.1).

    Attributes:
        fingerprint (str): The finding or request.
        summary (str): One line.
    """

    fingerprint: str
    summary: str


class PersonaVerdict(ContractModel):
    """The verdict of one persona for a milestone (§10.6.1).

    Attributes:
        persona (str): The persona.
        verdict (str): ``usable``, ``usable_with_workarounds``, ``not_usable`` or ``not_applicable``.
        provisional (bool): Whether its dossier is not approved yet.
        blocking_gaps (List[BlockingGap]): Its blocking gaps.
    """

    persona: PersonaId
    verdict: Literal["usable", "usable_with_workarounds", "not_usable", "not_applicable"]
    provisional: bool
    blocking_gaps: List[BlockingGap]


class Counts(ContractModel):
    """The counts of findings of a run.

    Attributes:
        new (int): New findings.
        seen_again (int): Findings seen again.
        close_proposed (int): Findings proposed for closing.
        by_kind (Dict[str, int]): Counts by kind.
        by_severity (Dict[str, int]): Counts by severity.
    """

    new: int = Field(strict=True)
    seen_again: int = Field(strict=True)
    close_proposed: int = Field(strict=True)
    by_kind: Dict[str, int]
    by_severity: Dict[str, int]


class MilestoneVerdict(ContractModel):
    """The verdict posted to the harness callback (``milestone-verdict.schema.json``, §3.7 and §10.6).

    Attributes:
        schema_version (str): Contract version, 1.x.
        run_id (str): The run.
        event_id (str): The event that started it.
        milestone (str): The milestone.
        build_version (str): The build.
        status (str): ``pass``, ``pass_with_findings``, ``blocked`` or ``qa_aborted``.
        flags (List[str]): The run's flags.
        personas (List[PersonaVerdict]): The verdict of each persona.
        counts (Counts): The counts of findings.
        coverage (Optional[Dict[str, float]]): Coverage ratios, from 0 to 1.
        report_url (str): Where REPORT.md is.
        completed_at (datetime): When the run completed.
    """

    schema_version: SchemaVersion
    run_id: RunId
    event_id: str
    milestone: Milestone
    build_version: str
    status: Literal["pass", "pass_with_findings", "blocked", "qa_aborted"]
    flags: List[
        Literal["degraded", "report_cap_reached", "explore_incomplete", "provisional_personas", "budget_hard_limit"]
    ]
    personas: List[PersonaVerdict]
    counts: Counts
    coverage: Optional[Dict[str, float]] = None
    report_url: str
    completed_at: Timestamp
