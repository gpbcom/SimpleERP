from __future__ import annotations

from pathlib import Path
from typing import ClassVar, List, Optional

from jsonschema import Draft202012Validator, SchemaError
from pydantic import JsonValue, ValidationError

from qa_orchestrator.contracts.registry import Contract, ContractRegistry
from qa_orchestrator.documents import DocumentReader
from qa_orchestrator.validate.issues import Check, CheckReport, json_path


class SchemaCheck(Check):
    """Check the contracts: every schema is a valid JSON Schema 2020-12, every document follows its schema and model.

    Attributes:
        name (str): ``schemas``.
        registry (ContractRegistry): The contracts of the QA root.
        reader (DocumentReader): Reads the documents.

    Notes:
        - Each example of ``contracts/examples/`` and each document under a contract's locations (``ledger/``,
          ``outbox/``, ``personas/``, ``scenarios/``, ``events/``) is validated against the schema, each error
          reported with its file and JSON path, then loaded into the contract's model (QA-002).
        - The schema is the source of truth: a document the model refuses but the schema accepts is still reported,
          since the model must then be fixed.
    """

    name: ClassVar[str] = "schemas"

    def __init__(self, root: Path, registry: Optional[ContractRegistry] = None) -> None:
        """Create the check.

        Args:
            root (Path): The QA root.
            registry (Optional[ContractRegistry]): The contracts; read from the root by default.
        """
        super().__init__(root)
        self.registry = registry if registry else ContractRegistry(root)
        self.reader = DocumentReader()

    def _check_schema(self, contract: Contract, report: CheckReport) -> bool:
        """Check that a contract's schema exists and is a valid JSON Schema; tell whether documents can use it."""
        path = self.root / contract.schema_file
        if not path.is_file():
            report.add(contract.schema_file, "$", "The schema file is missing.")
            return False
        try:
            Draft202012Validator.check_schema(self.registry.schema(contract.name))
        except SchemaError as error:
            report.add(contract.schema_file, json_path(list(error.absolute_path)), f"Invalid schema: {error.message}")
            return False
        except ValueError as error:
            report.add(contract.schema_file, "$", f"The schema does not parse: {error}")
            return False
        report.count("schemas")
        return True

    def validate_document(self, contract: Contract, path: Path, report: CheckReport) -> None:
        """Validate one document against its contract's schema, then load it into the contract's model.

        Args:
            contract (Contract): The contract it follows.
            path (Path): The document.
            report (CheckReport): Where its problems are recorded.
        """
        name = self.relative(path)
        try:
            loaded = self.reader.read(path)
        except ValueError as error:
            report.add(name, "$", str(error))
            return
        documents: List[JsonValue] = loaded if path.suffix == ".jsonl" and isinstance(loaded, list) else [loaded]
        for index, document in enumerate(documents):
            prefix = f"line {index + 1}: " if path.suffix == ".jsonl" else ""
            errors = sorted(
                self.registry.validator(contract.name).iter_errors(document), key=lambda found: str(found.json_path)
            )
            for failure in errors:
                report.add(name, prefix + failure.json_path, failure.message)
            if errors:
                continue
            try:
                contract.model.model_validate(document)
            except ValidationError as error:
                for detail in error.errors():
                    report.add(name, prefix + json_path(list(detail["loc"])), f"Model: {detail['msg']}")
                continue
            report.count("documents")

    def run(self) -> CheckReport:
        """Check every schema, every example and every document of the contracts' locations.

        Returns:
            CheckReport: The problems, each with its file and JSON path.
        """
        report = CheckReport(self.name)
        known = {contract.schema_file for contract in self.registry.CONTRACTS}
        for path in sorted((self.root / "contracts").glob("*.schema.json")):
            if self.relative(path) not in known:
                report.add(self.relative(path), "$", "No contract of the registry has this schema.")
        for contract in self.registry.CONTRACTS:
            if not self._check_schema(contract, report):
                continue
            example = self.root / contract.example_file
            if example.is_file():
                self.validate_document(contract, example, report)
            else:
                report.add(contract.example_file, "$", "The example file is missing.")
            for pattern in contract.locations:
                for path in sorted(self.root.glob(pattern)):
                    self.validate_document(contract, path, report)
        return report
