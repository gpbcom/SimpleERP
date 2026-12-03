from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import Dict, List, Optional

# First-party imports
from erp_ci.models.json_types import JsonTypes
from erp_ci.spec_checks.new_statements.statement_reader import StatementReader
from erp_ci.spec_checks.new_statements.unsourced_values import UnsourcedValues
from erp_ci.spec_checks.spec_ids.spec_ids_client import SpecIdsClient


class NewStatements:
    """The statements a pull request adds to the specification pages, with their sources and unsourced values.

    Attributes:
        root (Path): The repository to read.
        reader (StatementReader): Finds the added statements.
        values (UnsourcedValues): Works out the sources, the marker and the value of each.
        spec_ids (SpecIdsClient): Resolves the IDs, through the harness command run as a child process.
        logger (Logger): Logger instance.

    Notes:
        - **The IDs are resolved only by ``SpecIdsClient``**: one ``citations`` call covers every changed page.
        - A statement is unsourced when it holds a value, cites no source and carries no ``(Proposed)`` marker
          (BR-F25-16, UC-F25-23).
    """

    def __init__(
        self,
        root: Path,
        base: str,
        head: str,
        spec_ids: Optional[SpecIdsClient] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the check of one pull request.

        Args:
            root (Path): The repository to read.
            base (str): The git ref the pull request starts from.
            head (str): The git ref the pull request ends on.
            spec_ids (Optional[SpecIdsClient]): The resolver of IDs. Defaults to ``SpecIdsClient(root)``.
            logger (Optional[Logger]): Logger instance.
        """
        self.root = root.resolve()
        self.reader = StatementReader(self.root, base, head)
        self.values = UnsourcedValues(self.root)
        self.spec_ids = spec_ids if spec_ids else SpecIdsClient(self.root)
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def run(self) -> Dict[str, List[JsonTypes.Object]]:
        """Read the added statements of the pull request and list the unsourced values.

        Returns:
            Dict[str, List[JsonTypes.Object]]: The ``statements`` and the ``unsourced`` ones (page, line,
            statement).

        Raises:
            SECiError: When git fails, or ``SESpecIdsFailed`` when the resolver does.
        """
        found = self.reader.read()
        files = self.spec_ids.citations(list(found))
        statements: List[JsonTypes.Object] = []
        for page, spans in found.items():
            citations = files[page].citations if page in files else []
            statements.extend(self.values.evaluate(page, self.reader.lines[page], spans, citations))
        unsourced = [
            {"page": item["page"], "line": item["line"], "statement": item["text"]}
            for item in statements
            if item["value"] and not item["sources"] and not item["proposed"]
        ]
        self.logger.info("Found %d statements, %d unsourced.", len(statements), len(unsourced))
        return {"statements": statements, "unsourced": unsourced}
