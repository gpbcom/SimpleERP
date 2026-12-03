from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Tuple

# First-party imports
from erp_ci.models.json_types import JsonTypes
from erp_ci.spec_checks.spec_ids.spec_ids_client import SpecIdsClient


class AiFindings:
    """The findings of the AI checker that the specifications back, and the ones that go to ``ignored`` (BR-F25-16).

    Attributes:
        DECIDED (str): What the ``**Status:**`` line of a decided decision reads.
        root (Path): The root of the repository whose specifications are checked.
        spec_ids (SpecIdsClient): Resolves the decisions the AI checker names.
        logger (Logger): Logger instance.

    Notes:
        - **The AI checker is never trusted:** a finding is kept only when it points at a new statement of the pull
          request and, for a contradiction, at a decision that is decided.
        - The decisions are resolved only through ``spec_ids``, in one call for all of them.
    """

    DECIDED: ClassVar[str] = "✅ decided"

    def __init__(self, root: Path, spec_ids: SpecIdsClient, logger: Optional[Logger] = None) -> None:
        """Create the guard.

        Args:
            root (Path): The root of the repository whose specifications are checked.
            spec_ids (SpecIdsClient): Resolves the decisions the AI checker names.
            logger (Optional[Logger]): Logger instance.
        """
        self.root = root.resolve()
        self.spec_ids = spec_ids
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _decided_page(self, page: Optional[str]) -> Optional[str]:
        """Return the page when its ``**Status:**`` line reads decided.

        Args:
            page (Optional[str]): The page relative to the root, or None.

        Returns:
            Optional[str]: The page, or None when it is unknown, unreadable or not decided.
        """
        if page is None:
            return None
        try:
            lines = (self.root / page).read_text(encoding="utf-8").splitlines()
        except OSError:
            self.logger.warning("The decision page %s cannot be read.", page)
            return None
        status = [line for line in lines if line.startswith("**Status:**")]
        if not status or self.DECIDED not in status[0]:
            self.logger.debug("The decision page %s is not decided.", page)
            return None
        return page

    ############################
    # Publicly Exposed Methods #
    ############################

    def items(self, data: JsonTypes.Object, key: str) -> List[JsonTypes.Object]:
        """Read a list of objects out of a JSON object.

        Args:
            data (JsonTypes.Object): The JSON object.
            key (str): The key of the list.

        Returns:
            List[JsonTypes.Object]: The objects of the list, empty when the key is missing.
        """
        value = data.get(key)
        if not isinstance(value, list):
            self.logger.debug("The key %s holds no list.", key)
            return []
        return [item for item in value if isinstance(item, dict)]

    def location(self, item: JsonTypes.Object) -> Tuple[JsonTypes.Value, JsonTypes.Value]:
        """Return the page and the line of a finding.

        Args:
            item (JsonTypes.Object): The finding.

        Returns:
            Tuple[JsonTypes.Value, JsonTypes.Value]: Its page and its line.
        """
        return item.get("page"), item.get("line")

    def unsourced(
        self,
        findings: JsonTypes.Object,
        new: Dict[Tuple[JsonTypes.Value, JsonTypes.Value], JsonTypes.Object],
        seen: List[Tuple[JsonTypes.Value, JsonTypes.Value]],
    ) -> Tuple[List[JsonTypes.Object], List[JsonTypes.Object]]:
        """Keep the unsourced items of the AI checker that the specifications back.

        Args:
            findings (JsonTypes.Object): The AI checker's findings.
            new (Dict[Tuple[JsonTypes.Value, JsonTypes.Value], JsonTypes.Object]): The new statements, by page and line.
            seen (List[Tuple[JsonTypes.Value, JsonTypes.Value]]): The locations already listed, which this call extends.

        Returns:
            Tuple[List[JsonTypes.Object], List[JsonTypes.Object]]: The items kept, and the ones ignored with why.
        """
        kept: List[JsonTypes.Object] = []
        ignored: List[JsonTypes.Object] = []
        for item in self.items(findings, "unsourced"):
            statement = new.get(self.location(item))
            if statement is None:
                ignored.append({"finding": item, "why": "The statement is not a new one of this pull request."})
            elif statement.get("proposed"):
                ignored.append({"finding": item, "why": "The statement is marked as proposed."})
            elif self.location(item) not in seen:
                seen.append(self.location(item))
                kept.append({**item, "found_by": "ai checker"})
        self.logger.debug("Kept %d unsourced items and ignored %d.", len(kept), len(ignored))
        return kept, ignored

    def contradictions(
        self, findings: JsonTypes.Object, new: Dict[Tuple[JsonTypes.Value, JsonTypes.Value], JsonTypes.Object]
    ) -> Tuple[List[JsonTypes.Object], List[JsonTypes.Object]]:
        """Keep the contradictions of the AI checker whose decision is decided.

        Args:
            findings (JsonTypes.Object): The AI checker's findings.
            new (Dict[Tuple[JsonTypes.Value, JsonTypes.Value], JsonTypes.Object]): The new statements, by page and line.

        Returns:
            Tuple[List[JsonTypes.Object], List[JsonTypes.Object]]: The items kept with their ``decision_page``, and
            the ones ignored with why.

        Raises:
            SESpecIdsFailed: When the resolver fails.
        """
        items = self.items(findings, "contradictions")
        decisions = sorted({str(item["decision"]) for item in items if isinstance(item.get("decision"), str)})
        pages = self.spec_ids.resolve_ids(decisions)
        kept: List[JsonTypes.Object] = []
        ignored: List[JsonTypes.Object] = []
        for item in items:
            decision = item.get("decision")
            page = self._decided_page(pages.get(decision) if isinstance(decision, str) else None)
            if self.location(item) not in new:
                ignored.append({"finding": item, "why": "The statement is not a new one of this pull request."})
            elif page is None:
                ignored.append({"finding": item, "why": "The decision is unknown or not decided."})
            else:
                kept.append({**item, "decision_page": page})
        self.logger.debug("Kept %d contradictions and ignored %d.", len(kept), len(ignored))
        return kept, ignored
