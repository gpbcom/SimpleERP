from __future__ import annotations

from datetime import date
from typing import List, Literal, Optional, Union

from pydantic import AwareDatetime, Field, model_validator

from qa_orchestrator.contracts.common import (
    ContractModel,
    Level,
    NeedId,
    OpenContractModel,
    PersonaId,
    SchemaVersion,
    SourceId,
    Timestamp,
)


class ResearchedBy(ContractModel):
    """Who researched a dossier.

    Attributes:
        model (str): The model ID, such as ``claude-fable-5-2``.
        effort (str): The reasoning effort.
        run (str): The research run.
    """

    model: str
    effort: Literal["low", "medium", "high", "xhigh", "max"]
    run: str


class Identity(ContractModel):
    """Who the persona is.

    Attributes:
        summary (str): One or two sentences.
        language (str): The language on screen, such as ``fr-FR``.
        devices (Optional[List[str]]): The devices the persona uses.
        software_skill (str): ``novice``, ``intermediate`` or ``expert``.
    """

    summary: str
    language: str
    devices: Optional[List[str]] = None
    software_skill: Literal["novice", "intermediate", "expert"]


class Need(ContractModel):
    """One item of a dossier (§4.5).

    Attributes:
        id (str): ``N-<persona>-<nnn>``.
        kind (str): What kind of need it is.
        frequency (str): How often it happens.
        title (str): A short title.
        description (Optional[str]): What the persona does.
        mandatory (Optional[bool]): Whether a regulation makes it mandatory.
        applies_from (Optional[date]): When a regulation starts to apply.
        erp_touchpoint (str): ``direct``, ``indirect`` or ``none``.
        counterparts (Optional[List[str]]): Who the persona exchanges with.
        inputs (Optional[List[str]]): What the task starts from.
        outputs (Optional[List[str]]): What the task produces.
        volume (Optional[str]): The typical volume.
        pains (Optional[List[str]]): What goes wrong.
        importance (str): low, medium or high.
        confidence (str): low, medium or high.
        sources (List[str]): The sources, ``S-<nnn>``.
    """

    id: NeedId
    kind: Literal["task", "counterpart", "regulation", "pain", "expectation", "seasonality", "change"]
    frequency: Literal["daily", "weekly", "monthly", "quarterly", "yearly", "year_end", "event"]
    title: str
    description: Optional[str] = None
    mandatory: Optional[bool] = None
    applies_from: Optional[date] = None
    erp_touchpoint: Literal["direct", "indirect", "none"]
    counterparts: Optional[List[str]] = None
    inputs: Optional[List[str]] = None
    outputs: Optional[List[str]] = None
    volume: Optional[str] = None
    pains: Optional[List[str]] = None
    importance: Level
    confidence: Level
    sources: List[SourceId] = Field(min_length=1)

    @model_validator(mode="after")
    def validate_mandatory(self) -> Need:
        """Refuse a mandatory need that is not a regulation (Appendix C).

        Returns:
            Need: The need, unchanged.

        Raises:
            ValueError: When ``mandatory`` is true on a need of another kind.
        """
        if self.mandatory is True and self.kind != "regulation":
            raise ValueError("Invalid mandatory: True. Only a need of kind regulation can be mandatory.")
        return self


class Contradiction(OpenContractModel):
    """Two or more needs whose sources disagree (§4.4.3).

    Attributes:
        needs (List[str]): The needs concerned.
        description (str): What the sources disagree on.
    """

    needs: List[NeedId]
    description: str


class Review(ContractModel):
    """The human review of a dossier (§4.7).

    Attributes:
        reviewer (Optional[str]): Who reviewed it.
        reviewed_at (Optional[datetime]): When.
        notes (Optional[str]): The reviewer's notes.
    """

    reviewer: Optional[str]
    reviewed_at: Union[AwareDatetime, None]
    notes: Optional[str]


class PersonaDossier(ContractModel):
    """The research file of one persona (``persona-dossier.schema.json``, §4.5).

    Attributes:
        schema_version (str): Contract version, 1.x.
        persona_id (str): The persona.
        status (str): ``draft``, ``approved`` or ``superseded``.
        spec_bundle_version (str): The spec bundle the research read.
        researched_at (datetime): When the research ran.
        researched_by (ResearchedBy): Which model and run.
        identity (Identity): Who the persona is.
        needs (List[Need]): At most 150 needs.
        contradictions (List[Contradiction]): Disagreements between sources.
        review (Review): The human review.
    """

    schema_version: SchemaVersion
    persona_id: PersonaId
    status: Literal["draft", "approved", "superseded"]
    spec_bundle_version: str
    researched_at: Timestamp
    researched_by: ResearchedBy
    identity: Identity
    needs: List[Need] = Field(max_length=150)
    contradictions: List[Contradiction]
    review: Review
