from __future__ import annotations

# Standard library imports
import json
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_harness.checks.check_repository import CheckRepository
from erp_harness.models.json_types import JsonTypes


class VerdictPages:
    """The whole verdict of a ticket's checks, in ``tests-evidences/verdict.json``, and its pages for the workflow.

    Attributes:
        VERDICT_FILE (str): The file of the verdict, in the ticket's ``tests-evidences/`` folder.
        PAGE_BYTES (int): The most bytes of failure lines one page holds.
        DETAIL_CHARS (int): The most characters of a failure's detail a page line keeps.
        root (Path): The repository whose ``docs/tickets/<ID>/`` holds the verdict.
        logger (Logger): Logger instance.

    Notes:
        - **The workflow routes every failure, never the part of the verdict an agent could read** (L-93). The verdict
          is the last line ``checks.py`` prints, and the verifier returned what its Bash tool showed of it: on T1.57
          (2026-12-11) the output was cut, and two rounds in a row it returned 6 failures where the checks had found
          more than 80, so the tasks already integrated never got theirs and the run could not converge.
        - ``checks.py`` writes the verdict it prints to ``verdict.json`` too, after removing the previous one when it
          starts, so that a run killed before its end leaves no verdict of an earlier round.
        - ``verdict.py page`` prints the failures in pages, each small enough for a runner to relay whole (TKT-7, as
          ``plan.py outline --part``): a header line with the page's number and size, then one JSON line per failure,
          with its index in ``verdict.json``, its check, its file, its environment flag and the start of its detail.
          The fixers read the whole detail in ``verdict.json``.
    """

    VERDICT_FILE: ClassVar[str] = "verdict.json"
    PAGE_BYTES: ClassVar[int] = 9_000
    DETAIL_CHARS: ClassVar[int] = 80

    def __init__(self, root: Optional[Path] = None, logger: Optional[Logger] = None) -> None:
        """Create the pages.

        Args:
            root (Optional[Path]): The repository, ``CheckRepository.ROOT`` by default.
            logger (Optional[Logger]): Logger instance.
        """
        self.root = root if root is not None else CheckRepository.ROOT
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _line(self, index: int, failure: JsonTypes.Value) -> str:
        """Return the page line of one failure.

        Args:
            index (int): The failure's index in the verdict's ``failures``.
            failure (JsonTypes.Value): The failure, as the verdict holds it.

        Returns:
            str: One compact JSON object: ``n``, ``check``, ``file``, ``environment`` and ``detail``.

        Notes:
            - Runs for every event: ``_paged`` logs how many lines make how many pages.
        """
        item = failure if isinstance(failure, dict) else {}
        detail = " ".join(str(item.get("detail", "")).split())[: self.DETAIL_CHARS]
        line: JsonTypes.Object = {
            "n": index,
            "check": str(item.get("check", "")),
            "file": str(item.get("file", "")),
            "environment": bool(item.get("environment", False)),
            "detail": detail,
        }
        return json.dumps(line, ensure_ascii=False, separators=(",", ":"))

    def _paged(self, lines: List[str]) -> List[List[str]]:
        """Return the failure lines cut into pages of at most ``PAGE_BYTES`` bytes, in order.

        Args:
            lines (List[str]): The failure lines.

        Returns:
            List[List[str]]: The pages, one at least, a line longer than a page alone on its own.
        """
        pages: List[List[str]] = [[]]
        size = 0
        for line in lines:
            length = len(line.encode("utf-8")) + 1
            if pages[-1] and size + length > self.PAGE_BYTES:
                pages.append([])
                size = 0
            pages[-1].append(line)
            size += length
        self.logger.debug("%d failure lines make %d pages.", len(lines), len(pages))
        return pages

    ############################
    # Publicly Exposed Methods #
    ############################

    def verdict_path(self, ticket: str) -> Path:
        """Return ``docs/tickets/<ID>/tests-evidences/verdict.json``.

        Args:
            ticket (str): The ticket ID.

        Returns:
            Path: The file of the verdict.
        """
        return self.root / "docs" / "tickets" / ticket / "tests-evidences" / self.VERDICT_FILE

    def forget(self, ticket: str) -> None:
        """Remove the verdict of an earlier run, so that a run that does not end leaves none behind.

        Args:
            ticket (str): The ticket ID.
        """
        path = self.verdict_path(ticket)
        if path.is_file():
            path.unlink()
            self.logger.debug("Removed the verdict of an earlier run of %s.", ticket)

    def write(self, ticket: str, verdict: JsonTypes.Object) -> Path:
        """Write the whole verdict of the checks to ``verdict.json``.

        Args:
            ticket (str): The ticket ID.
            verdict (JsonTypes.Object): The verdict ``checks.py`` prints.

        Returns:
            Path: The file written.
        """
        path = self.verdict_path(ticket)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(verdict, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        failures = verdict.get("failures")
        self.logger.info(
            "Wrote the verdict of %s, %d failures.", ticket, len(failures) if isinstance(failures, list) else 0
        )
        return path

    def read(self, ticket: str) -> Optional[JsonTypes.Object]:
        """Return the verdict of the last run of the checks.

        Args:
            ticket (str): The ticket ID.

        Returns:
            Optional[JsonTypes.Object]: The verdict, or None when the file is missing or does not hold a verdict.
        """
        path = self.verdict_path(ticket)
        if not path.is_file():
            self.logger.info("No verdict of %s: %s is missing.", ticket, path)
            return None
        try:
            verdict = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as error:
            self.logger.warning("The verdict of %s is unreadable: %s.", ticket, type(error).__name__)
            return None
        if not isinstance(verdict, dict) or not isinstance(verdict.get("failures"), list):
            self.logger.warning("The verdict of %s holds no list of failures.", ticket)
            return None
        return verdict

    def pages(self, verdict: JsonTypes.Object) -> List[List[str]]:
        """Return the failure lines of a verdict, cut into pages.

        Args:
            verdict (JsonTypes.Object): The verdict.

        Returns:
            List[List[str]]: The pages, in the order of the verdict's failures.
        """
        failures = verdict.get("failures")
        listed = failures if isinstance(failures, list) else []
        self.logger.debug("The verdict holds %d failures.", len(listed))
        return self._paged([self._line(index, failure) for index, failure in enumerate(listed)])

    def page(self, verdict: JsonTypes.Object, number: int) -> Optional[List[str]]:
        """Return the lines of one page: its header, then one line per failure.

        Args:
            verdict (JsonTypes.Object): The verdict.
            number (int): The page, counted from 1.

        Returns:
            Optional[List[str]]: The lines, or None when the verdict has no such page.

        Notes:
            The header is ``{"page", "pages", "count", "total", "passed"}``: ``count`` failure lines follow it, so that
            the workflow knows when a runner dropped one.
        """
        pages = self.pages(verdict)
        if not 1 <= number <= len(pages):
            self.logger.info("The verdict has %d pages, not a page %d.", len(pages), number)
            return None
        lines = pages[number - 1]
        header: JsonTypes.Object = {
            "page": number,
            "pages": len(pages),
            "count": len(lines),
            "total": sum(len(page) for page in pages),
            "passed": bool(verdict.get("passed", False)),
        }
        return [json.dumps(header, separators=(",", ":")), *lines]
