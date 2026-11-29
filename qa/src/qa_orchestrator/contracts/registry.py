from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import ClassVar, Dict, List, Mapping, Tuple, Type

from jsonschema import Draft202012Validator
from pydantic import BaseModel, JsonValue

from qa_orchestrator.contracts.feature_request import FeatureRequest
from qa_orchestrator.contracts.finding import Finding
from qa_orchestrator.contracts.milestone_event import MilestoneEvent
from qa_orchestrator.contracts.milestone_verdict import MilestoneVerdict
from qa_orchestrator.contracts.persona_dossier import PersonaDossier
from qa_orchestrator.contracts.release_manifest import ReleaseManifest
from qa_orchestrator.contracts.scenario import Scenario


@dataclass(frozen=True)
class Contract:
    """One contract of ``contracts/``: its schema, its example and its model.

    Attributes:
        name (str): The contract's name, such as ``finding``.
        model (Type[BaseModel]): The pydantic model that matches the schema (QA-002).
        locations (Tuple[str, ...]): The globs, relative to the QA root, of the documents that follow it.
    """

    name: str
    model: Type[BaseModel]
    locations: Tuple[str, ...] = ()

    @property
    def schema_file(self) -> str:
        """The schema's path, relative to the QA root."""
        return f"contracts/{self.name}.schema.json"

    @property
    def example_file(self) -> str:
        """The example's path, relative to the QA root."""
        return f"contracts/examples/{self.name}.example.json"


class ContractRegistry:
    """Every contract of Appendix C, with its model and where its documents live.

    Attributes:
        CONTRACTS (Tuple[Contract, ...]): The seven contracts, in the order of Appendix C.
        root (Path): The QA root, which holds ``contracts/``.
        validators (Dict[str, Draft202012Validator]): The schema validators, built once each.

    Notes:
        The locations are the extension point of ``qa validate``: a document saved under one of them is validated
        against its schema (dossiers, scenarios, the ledger, the outbox), whichever ticket writes it.
    """

    CONTRACTS: ClassVar[Tuple[Contract, ...]] = (
        Contract("milestone-event", MilestoneEvent, ("events/*.json",)),
        Contract("release-manifest", ReleaseManifest),
        Contract("persona-dossier", PersonaDossier, ("personas/*/dossier.yaml",)),
        Contract("scenario", Scenario, ("scenarios/*/SC-*.yaml",)),
        Contract("finding", Finding, ("ledger/findings/*.json",)),
        Contract(
            "feature-request", FeatureRequest, ("ledger/feature-requests/*.json", "outbox/feature-requests/*.json")
        ),
        Contract("milestone-verdict", MilestoneVerdict),
    )

    def __init__(self, root: Path) -> None:
        """Create the registry of one QA root.

        Args:
            root (Path): The QA root.
        """
        self.root = root
        self.validators: Dict[str, Draft202012Validator] = {}

    def names(self) -> List[str]:
        """Return the name of every contract, in the order of Appendix C."""
        return [contract.name for contract in self.CONTRACTS]

    def get(self, name: str) -> Contract:
        """Return one contract by name.

        Args:
            name (str): The contract's name, such as ``finding``.

        Returns:
            Contract: The contract.

        Raises:
            KeyError: When no contract has that name.
        """
        for contract in self.CONTRACTS:
            if contract.name == name:
                return contract
        raise KeyError(f"Unknown contract: {name!r}. Known contracts: {', '.join(self.names())}.")

    def schema(self, name: str) -> Mapping[str, JsonValue]:
        """Read one contract's JSON Schema.

        Args:
            name (str): The contract's name.

        Returns:
            Mapping[str, JsonValue]: The schema.
        """
        path = self.root / self.get(name).schema_file
        loaded: Mapping[str, JsonValue] = json.loads(path.read_text(encoding="utf-8"))
        return loaded

    def validator(self, name: str) -> Draft202012Validator:
        """Return the validator of one contract's schema, with format checking on.

        Args:
            name (str): The contract's name.

        Returns:
            Draft202012Validator: The validator.
        """
        if name not in self.validators:
            self.validators[name] = Draft202012Validator(
                self.schema(name), format_checker=Draft202012Validator.FORMAT_CHECKER
            )
        return self.validators[name]
