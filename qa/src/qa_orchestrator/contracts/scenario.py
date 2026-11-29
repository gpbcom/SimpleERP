from __future__ import annotations

import re
from typing import ClassVar, List, Literal, Optional, Union

from pydantic import Field, model_validator

from qa_orchestrator.contracts.common import (
    ContractModel,
    DecisionId,
    Milestone,
    NeedId,
    OpenContractModel,
    PersonaId,
    RuleId,
    SchemaVersion,
    Severity,
    SpecId,
    Timestamp,
)


class Ambiguity(OpenContractModel):
    """A question the specs do not answer (§5.7).

    Attributes:
        question (str): What can't be decided.
        spec_refs (List[str]): The spec items concerned.
        options (Optional[List[str]]): The readings considered.
        impact (Optional[str]): What it blocks.
    """

    question: str
    spec_refs: List[SpecId]
    options: Optional[List[str]] = None
    impact: Optional[str] = None


class Scenario(ContractModel):
    """A test design tied to rules and spec IDs (``scenario.schema.json``, §5.3).

    Attributes:
        CITATION (re.Pattern[str]): What every ``then`` line must cite.
        schema_version (str): Contract version, 1.x.
        id (str): ``SC-<milestone>-<area>-<nnnn>``.
        title (str): What the scenario checks.
        kind (str): ``rule``, ``journey``, ``ux`` or ``upgrade``.
        persona (str): The persona, or ``*`` for a common rule.
        milestone_introduced (str): The milestone that delivered the main spec item.
        spec_refs (List[str]): The spec items, at least one.
        decision_refs (Optional[List[str]]): The decision records.
        rule_refs (List[str]): The rules checked; at least one for a rule scenario.
        need_refs (Optional[List[str]]): The dossier needs that motivate it.
        fixtures (List[str]): The fixtures it declares.
        clock (datetime): The test clock it sets.
        surfaces (List[str]): Where it checks.
        given (List[str]): The preconditions.
        when (List[str]): The actions, at least one.
        then (List[str]): The expected results, each citing a spec item or decision record.
        oracle (str): How the result is decided (§5.5).
        severity_if_failed (Optional[str]): The severity of a failure.
        ambiguity (Optional[Ambiguity]): The open question, if any.
        script (Optional[str]): The script that implements it.
        status (str): ``draft``, ``candidate``, ``accepted`` or ``retired``.
    """

    CITATION: ClassVar[re.Pattern[str]] = re.compile(r"(SPEC-[A-Z0-9-]+|DR-[0-9]{4})")

    schema_version: SchemaVersion
    id: str = Field(pattern=r"^SC-P([0-9]|1[0-2])-[A-Z0-9]+-[0-9]{4}$")
    title: str
    kind: Literal["rule", "journey", "ux", "upgrade"]
    persona: Union[PersonaId, Literal["*"]]
    milestone_introduced: Milestone
    spec_refs: List[SpecId] = Field(min_length=1)
    decision_refs: Optional[List[DecisionId]] = None
    rule_refs: List[RuleId]
    need_refs: Optional[List[NeedId]] = None
    fixtures: List[str]
    clock: Timestamp
    surfaces: List[Literal["ui", "api", "integration", "document"]] = Field(min_length=1)
    given: List[str]
    when: List[str] = Field(min_length=1)
    then: List[str] = Field(min_length=1)
    oracle: Literal["exact", "invariant", "state", "permission", "document", "judge"]
    severity_if_failed: Optional[Severity] = None
    ambiguity: Optional[Ambiguity] = None
    script: Optional[str] = None
    status: Literal["draft", "candidate", "accepted", "retired"]

    @model_validator(mode="after")
    def validate_rules_of_the_schema(self) -> Scenario:
        """Apply the rules Appendix C encodes in the scenario schema.

        Returns:
            Scenario: The scenario, unchanged.

        Raises:
            ValueError: When a ``then`` line cites nothing, a judge oracle is not on a ux scenario, or a rule scenario
                names no rule.
        """
        uncited = [line for line in self.then if not self.CITATION.search(line)]
        if uncited:
            raise ValueError(f"Invalid then: {uncited[0]!r}. Every then line must cite a SPEC- or DR- reference.")
        if self.oracle == "judge" and self.kind != "ux":
            raise ValueError(f"Invalid kind: {self.kind!r}. A scenario with the judge oracle must be of kind ux.")
        if self.kind == "rule" and not self.rule_refs:
            raise ValueError("Invalid rule_refs: []. A rule scenario must name at least one rule.")
        return self
