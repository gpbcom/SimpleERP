from __future__ import annotations

from typing import List, Literal, Optional

from pydantic import Field, model_validator

from qa_orchestrator.contracts.common import (
    ContractModel,
    Milestone,
    NeedId,
    PersonaId,
    RunId,
    SchemaVersion,
    SourceId,
    SpecId,
)


class SpecSearch(ContractModel):
    """What the request screener found in the specs (§9.3).

    Attributes:
        result (str): ``none_found``, ``partial`` or ``planned_later``.
        spec_refs (Optional[List[str]]): The spec items found.
        planned_milestone (Optional[str]): Where the need is planned, required for a sequencing request.
        queries (List[str]): The queries the screener ran, at least one.
    """

    result: Literal["none_found", "partial", "planned_later"]
    spec_refs: Optional[List[SpecId]] = None
    planned_milestone: Optional[Milestone] = None
    queries: List[str] = Field(min_length=1)


class RequestEvidence(ContractModel):
    """Why a request is filed: dossier sources, friction events, or both.

    Attributes:
        dossier_sources (Optional[List[str]]): The dossier sources.
        friction (Optional[List[str]]): The friction events, as paths with a line.
    """

    dossier_sources: Optional[List[SourceId]] = None
    friction: Optional[List[str]] = None

    @model_validator(mode="after")
    def validate_some_evidence(self) -> RequestEvidence:
        """Refuse a request with no evidence at all.

        Returns:
            RequestEvidence: The evidence, unchanged.

        Raises:
            ValueError: When neither dossier sources nor friction events are given.
        """
        if self.dossier_sources is None and self.friction is None:
            raise ValueError("Invalid evidence: {}. Give dossier_sources, friction, or both.")
        return self


class Impact(ContractModel):
    """The impact score of a request (§9.3).

    Attributes:
        frequency (str): How often the need arises.
        pain (str): How much it hurts.
        personas_affected (int): At least one.
        score (float): The computed score.
    """

    frequency: Literal["daily", "weekly", "monthly", "quarterly", "yearly", "event"]
    pain: Literal["blocked", "workaround", "slower", "annoyance"]
    personas_affected: int = Field(ge=1, strict=True)
    score: float = Field(ge=0)


class Channel(ContractModel):
    """Where a request was filed (§9.4).

    Attributes:
        state (Optional[str]): ``outbox``, ``filed_in_app``, ``mirrored`` or ``pending_in_app``.
        in_app_number (Optional[str]): The number the support menu gave.
        sink_ref (Optional[str]): The mirrored item in the sink.
    """

    state: Optional[Literal["outbox", "filed_in_app", "mirrored", "pending_in_app"]] = None
    in_app_number: Optional[str] = None
    sink_ref: Optional[str] = None


class FeatureRequest(ContractModel):
    """The metadata of a feature request (``feature-request.schema.json``, §9.5).

    Attributes:
        schema_version (str): Contract version, 1.x.
        fingerprint (str): ``fr_`` and 16 hex digits.
        type (str): ``new_capability``, ``improvement``, ``regulatory`` or ``sequencing``.
        persona (str): The persona that files it.
        milestone (str): The milestone of the run.
        run_id (str): The run.
        run_tag (str): The run tag, ``qa`` and 6 hex digits.
        need_refs (List[str]): The dossier needs.
        spec_search (SpecSearch): What the specs say.
        evidence (RequestEvidence): Why it is filed.
        impact (Impact): Its impact score.
        channel (Optional[Channel]): Where it was filed.
    """

    schema_version: SchemaVersion
    fingerprint: str = Field(pattern=r"^fr_[0-9a-f]{16}$")
    type: Literal["new_capability", "improvement", "regulatory", "sequencing"]
    persona: PersonaId
    milestone: Milestone
    run_id: RunId
    run_tag: str = Field(pattern=r"^qa[0-9a-f]{6}$")
    need_refs: List[NeedId]
    spec_search: SpecSearch
    evidence: RequestEvidence
    impact: Impact
    channel: Optional[Channel] = None

    @model_validator(mode="after")
    def validate_sequencing(self) -> FeatureRequest:
        """Apply the rule of Appendix C: a sequencing request names the milestone where the need is planned.

        Returns:
            FeatureRequest: The request, unchanged.

        Raises:
            ValueError: When a sequencing request has no planned milestone or a search result other than
                ``planned_later``.
        """
        if self.type == "sequencing" and (
            self.spec_search.planned_milestone is None or self.spec_search.result != "planned_later"
        ):
            raise ValueError(
                "Invalid spec_search for a sequencing request. It needs result planned_later and a planned_milestone."
            )
        return self
