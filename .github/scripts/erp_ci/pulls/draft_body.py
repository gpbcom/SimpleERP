from __future__ import annotations

# Standard library imports
import re
from logging import Logger, getLogger
from typing import Dict, List, Optional, cast

# First-party imports
from erp_ci.models.json_types import JsonTypes


class DraftBody:
    """Render the body of a draft pull request from its template, the summary and the verification.

    Attributes:
        repo (str): The repository, ``owner/name``.
        screenshots (List[str]): The screenshots, as paths of the repository.
        logger (Logger): Logger instance.
    """

    def __init__(self, repo: str, screenshots: List[str], logger: Optional[Logger] = None) -> None:
        """Keep what the links of the body are made from.

        Args:
            repo (str): The repository, ``owner/name``.
            screenshots (List[str]): The screenshots, as paths of the repository.
            logger (Optional[Logger]): Logger instance.
        """
        self.repo = repo
        self.screenshots = screenshots
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _fence(self, lines: List[str]) -> str:
        """Wrap lines in a code fence longer than any backtick run they hold.

        Args:
            lines (List[str]): The lines, kept verbatim.

        Returns:
            str: The fenced block.
        """
        self.logger.debug("Fencing %d lines.", len(lines))
        longest = max([len(run) for line in lines for run in re.findall(r"`+", line)] + [2])
        fence = "`" * (longest + 1)
        return "\n".join([fence, *lines, fence])

    def _values(self, summary: JsonTypes.Object, verification: JsonTypes.Object, sha: str) -> Dict[str, str]:
        """Compute what each placeholder is replaced with.

        Args:
            summary (JsonTypes.Object): The validated summary.
            verification (JsonTypes.Object): The validated verification.
            sha (str): The verified commit.

        Returns:
            Dict[str, str]: The text of each placeholder.
        """
        self.logger.debug("Computing the placeholders of %s.", sha)
        changes = "\n".join(f"- {item}" for item in cast(List[str], summary["changes"]))
        entries = cast(List[Dict[str, str]], summary["acceptance"])
        acceptance = "\n".join(f"- {entry['criterion']}: {entry['result']}" for entry in entries)
        limits = cast(List[str], summary["known_limits"])
        checks = cast(List[JsonTypes.Object], verification["checks"])
        commands = self._fence(
            [f"exit {check['exit_code']} | {check['command']} | evidence: {check['evidence']}" for check in checks]
        )
        if self.screenshots:
            shots = "\n\n".join(
                f"![{path}](https://github.com/{self.repo}/blob/{sha}/{path}?raw=true)" for path in self.screenshots
            )
        else:
            shots = "This ticket is not FRONTEND: it has no screenshots."
        return {
            "issue": f"#{summary['issue']}",
            "problem": str(summary["problem"]).strip(),
            "changes": changes,
            "acceptance": acceptance,
            "verified_commit": sha,
            "commands": commands,
            "known_limits": "\n".join(f"- {item}" for item in limits) if limits else "None reported.",
            "review": str(summary["review"]).strip(),
            "screenshots": shots,
            "ci": "The GitHub CI results are not reported yet. They are separate from the local checks above.",
        }

    ############################
    # Publicly Exposed Methods #
    ############################

    def render(self, template: str, summary: JsonTypes.Object, verification: JsonTypes.Object, sha: str) -> str:
        """Replace each placeholder in one pass, so that a value holding braces is never replaced again.

        Args:
            template (str): The template text.
            summary (JsonTypes.Object): The validated summary.
            verification (JsonTypes.Object): The validated verification.
            sha (str): The verified commit.

        Returns:
            str: The body.
        """
        values = self._values(summary, verification, sha)
        parts = re.split(r"(\{\{\w+\}\})", template)
        self.logger.debug("Rendering the body of %d parts for %s.", len(parts), sha)
        return "".join(values.get(part[2:-2], part) if part.startswith("{{") else part for part in parts)
