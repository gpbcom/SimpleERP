from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional

# First-party imports
from erp_ci.models.json_types import JsonTypes


class TemplateChecker:
    """The ``templates`` tool check: a page keeps the ``## `` sections of its template, in order (BR-F25-16).

    Attributes:
        TEMPLATES (Dict[str, str]): The template file of each kind of page, as ``_templates/`` names it.
        TEMPLATES_FOLDER (str): The folder of the templates, relative to the root.
        root (Path): The repository under check.
        logger (Logger): Logger instance.

    Notes:
        - The kind is read from the ID of the page's file name, which ``spec_ids.py`` returns: no ID pattern is
          written here. An ID with no dash is a decision.
        - Extra sections are allowed. A page whose kind has no template is not checked.
    """

    TEMPLATES: ClassVar[Dict[str, str]] = {
        "UC": "use-case.md",
        "BR": "business-rule.md",
        "E": "entity.md",
        "FL": "flow.md",
        "S": "screen.md",
        "REQ": "requirement.md",
        "D": "decision.md",
    }
    TEMPLATES_FOLDER: ClassVar[str] = "docs/specs/_templates"

    def __init__(self, root: Path, logger: Optional[Logger] = None) -> None:
        """Create the check.

        Args:
            root (Path): The repository under check.
            logger (Optional[Logger]): Logger instance.
        """
        self.root = root
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _template_name(self, spec_id: Optional[str]) -> Optional[str]:
        """Return the template file that fits an ID.

        Args:
            spec_id (Optional[str]): The ID of the page's file name, or None.

        Returns:
            Optional[str]: The file name in ``_templates/``, or None for a page that is not checked.
        """
        if not spec_id:
            self.logger.debug("The page has no ID, so it has no template.")
            return None
        parts = spec_id.split("-")
        kind = parts[0] if len(parts) > 1 else "D"
        if kind == "S" and parts[-1].startswith("L"):
            self.logger.debug("The ID %s is a list view.", spec_id)
            return "list-view.md"
        self.logger.debug("The ID %s is of the kind %s.", spec_id, kind)
        return self.TEMPLATES.get(kind)

    def _sections(self, lines: List[str]) -> List[str]:
        """Return the ``## `` headings of a page, in order.

        Args:
            lines (List[str]): Its lines.

        Returns:
            List[str]: The heading texts.
        """
        return [line[3:].strip() for line in lines if line.startswith("## ")]

    ############################
    # Publicly Exposed Methods #
    ############################

    def check(self, page: str, spec_id: Optional[str], lines: List[str]) -> List[JsonTypes.Object]:
        """List the sections of the page's template that the page lacks or has out of order.

        Args:
            page (str): The page, relative to the root.
            spec_id (Optional[str]): The ID of the page's file name, or None.
            lines (List[str]): Its lines.

        Returns:
            List[JsonTypes.Object]: One finding at most, at line 0 (the page as a whole).
        """
        name = self._template_name(spec_id)
        template = self.root / self.TEMPLATES_FOLDER / name if name else None
        if template is None or not template.is_file():
            return []
        wanted = self._sections(template.read_text(encoding="utf-8").splitlines())
        remaining = iter(self._sections(lines))
        missing = [heading for heading in wanted if heading not in remaining]
        if not missing:
            return []
        self.logger.debug("%s lacks %d sections of %s.", page, len(missing), name)
        message = f"The page lacks, or has out of order, the sections of {name}: {', '.join(missing)}."
        return [{"page": page, "line": 0, "message": message}]
