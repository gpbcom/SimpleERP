from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import List, Optional

# First-party imports
from erp_ci.models.json_types import JsonTypes
from erp_ci.spec_checks.spec_ids.models.spec_id_citation import SpecIdCitation


class IdChecker:
    """The ``ids`` tool check: every ID a page cites resolves to a page (UC-F25-23, BR-F25-16).

    Attributes:
        logger (Logger): Logger instance.

    Notes:
        **The IDs are read and resolved by ``spec_ids.py``**, through ``SpecIdsClient``: no ID pattern is written
        here, this class only reads the citations the child process returned.
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the check.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def check(self, page: str, citations: List[SpecIdCitation]) -> List[JsonTypes.Object]:
        """List the citations of a page that resolve to no page.

        Args:
            page (str): The page, relative to the root.
            citations (List[SpecIdCitation]): The IDs the page cites.

        Returns:
            List[JsonTypes.Object]: One finding per unknown ID, with its line and the ID as written.
        """
        findings: List[JsonTypes.Object] = []
        for citation in citations:
            if citation.page is None:
                message = f"The ID {citation.text} resolves to no page."
                findings.append({"page": page, "line": citation.line, "message": message})
        self.logger.debug("Found %d unknown IDs in %s.", len(findings), page)
        return findings
