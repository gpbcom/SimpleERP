from __future__ import annotations

from typing import List, Literal, Optional

from pydantic import Field, model_validator

from qa_orchestrator.contracts.common import (
    ContractModel,
    DecisionId,
    Level,
    Milestone,
    NeedId,
    RuleId,
    RunId,
    SchemaVersion,
    Severity,
    SpecId,
    Timestamp,
)


class FindingRefs(ContractModel):
    """What a finding traces back to (§5.1).

    Attributes:
        spec (Optional[List[str]]): The spec items.
        decisions (Optional[List[str]]): The decision records.
        rules (Optional[List[str]]): The rules.
        needs (Optional[List[str]]): The dossier needs.
        scenario (Optional[str]): The scenario.
        script (Optional[str]): The script.
    """

    spec: Optional[List[SpecId]] = None
    decisions: Optional[List[DecisionId]] = None
    rules: Optional[List[RuleId]] = None
    needs: Optional[List[NeedId]] = None
    scenario: Optional[str] = None
    script: Optional[str] = None


class Evidence(ContractModel):
    """One piece of evidence of a finding.

    Attributes:
        type (str): What kind of file it is.
        path (str): Where it is, under ``runs/`` or in artifact storage.
    """

    type: Literal["trace", "video", "screenshot", "har", "simulator_exchange", "document", "log", "friction"]
    path: str


class SinkRef(ContractModel):
    """Where a finding was reported.

    Attributes:
        name (Optional[str]): The sink, such as ``jira``.
        ref (Optional[str]): The item's reference in the sink.
        url (Optional[str]): The item's URL.
    """

    name: Optional[str] = None
    ref: Optional[str] = None
    url: Optional[str] = None


class Occurrence(ContractModel):
    """One run in which a finding was seen.

    Attributes:
        run_id (str): The run.
        milestone (str): Its milestone.
        build_version (str): The build it ran on.
        seen_at (datetime): When.
        result (str): ``failed``, ``passed`` or ``intermittent``.
        persona (Optional[str]): The persona that met it.
    """

    run_id: RunId
    milestone: Milestone
    build_version: str
    seen_at: Timestamp
    result: Literal["failed", "passed", "intermittent"]
    persona: Optional[str] = None


class Finding(ContractModel):
    """A finding of the ledger (``finding.schema.json``, §10.4).

    Attributes:
        schema_version (str): Contract version, 1.x.
        fingerprint (str): The stable hash of §10.4.1.
        kind (str): What the finding is (§1.7).
        title (str): At most 140 characters.
        severity (Optional[str]): S1 to S4, required for a bug.
        impact (Optional[str]): low, medium or high, for UX issues and requests.
        intermittent (Optional[bool]): Whether it fails only sometimes (§10.2.2).
        persona_scope (str): The persona, or ``*`` for a common rule.
        surface (str): Where it shows.
        symptom_class (str): What kind of symptom.
        refs (FindingRefs): What it traces back to.
        spec_quote (Optional[str]): The spec line it contradicts, required for a bug.
        expected (str): What the spec says should happen.
        actual (str): What happened.
        steps_to_reproduce (Optional[List[str]]): Required for a bug.
        error_reference (Optional[str]): The correlation ID the app showed.
        evidence (List[Evidence]): Its evidence.
        triage_reasoning (Optional[str]): Why triage classified it so.
        state (str): Where it is in its lifecycle (§10.4.3).
        sink (Optional[SinkRef]): Where it was reported.
        occurrences (List[Occurrence]): Every run that saw it.
    """

    schema_version: SchemaVersion
    fingerprint: str = Field(pattern=r"^(bug|ux|fr|amb)_[0-9a-f]{16}$")
    kind: Literal["bug", "ux_issue", "feature_request", "spec_ambiguity", "test_defect", "not_yet_delivered"]
    title: str = Field(max_length=140)
    severity: Optional[Severity] = None
    impact: Optional[Level] = None
    intermittent: Optional[bool] = None
    persona_scope: str
    surface: str
    symptom_class: str
    refs: FindingRefs
    spec_quote: Optional[str] = Field(default=None, max_length=220)
    expected: str
    actual: str
    steps_to_reproduce: Optional[List[str]] = None
    error_reference: Optional[str] = None
    evidence: List[Evidence]
    triage_reasoning: Optional[str] = None
    state: Literal[
        "new",
        "reported",
        "passing_once",
        "close_proposed",
        "closed",
        "reopened",
        "wont_fix",
        "duplicate",
        "quarantined",
    ]
    sink: Optional[SinkRef] = None
    occurrences: List[Occurrence] = Field(min_length=1)

    @model_validator(mode="after")
    def validate_bug(self) -> Finding:
        """Apply the rule of Appendix C: a bug cites the spec, quotes it and says how to reproduce it.

        Returns:
            Finding: The finding, unchanged.

        Raises:
            ValueError: When a bug lacks its severity, its quote, its steps or a spec or decision reference.
        """
        if self.kind != "bug":
            return self
        missing = [name for name in ("severity", "spec_quote", "steps_to_reproduce") if getattr(self, name) is None]
        if missing:
            raise ValueError(f"Invalid bug: no {missing[0]}. A bug needs a severity, a spec quote and its steps.")
        if not (self.refs.spec or self.refs.decisions):
            raise ValueError("Invalid refs: no spec item or decision record. A bug must cite at least one.")
        return self
