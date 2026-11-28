from __future__ import annotations

# Standard library imports
import json
from logging import Logger, getLogger
from pathlib import Path
from typing import Callable, Dict, List, Optional

# First-party imports
from erp_ci.github.gh_client import GhClient
from erp_ci.repository.models.exceptions import SERulesetFileUnnamed, SERulesetWriteFailed


class RulesetSync:
    """The rulesets of a folder, compared with the ones a repository holds on GitHub, through ``gh``.

    Attributes:
        repo (str): The repository, ``owner/name``.
        folder (Path): The folder of the ruleset files.
        dry_run (bool): Whether ``apply`` leaves GitHub unchanged.
        emit (Callable[[str], None]): Where each line of the report goes, as it is made.
        gh (GhClient): The client of ``gh``.
        logger (Logger): Logger instance.

    Notes:
        A ruleset that cannot be read, named or written ends the run on an ``SECiError`` the command prints: it is
        logged at ``INFO``, because a line at ``ERROR`` would add a second one to the command's stderr.
    """

    def __init__(
        self,
        repo: str,
        folder: Path,
        emit: Callable[[str], None],
        dry_run: bool = False,
        gh: Optional[GhClient] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the synchroniser of one repository.

        Args:
            repo (str): The repository, ``owner/name``.
            folder (Path): The folder of the ruleset files.
            emit (Callable[[str], None]): Where each line of the report goes.
            dry_run (bool): Whether ``apply`` makes no write.
            gh (Optional[GhClient]): The client of ``gh``. A new one by default.
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)
        self.gh = gh if gh else GhClient()
        self.emit = emit
        self.repo = repo
        self.folder = folder
        self.dry_run = dry_run

    ############################
    # Internal Helpers Methods #
    ############################

    def _read(self, args: List[str]) -> object:
        """Run a read-only ``gh`` call and return its JSON answer, or stop with GitHub's message."""
        parsed: object = json.loads(self.gh.output(args, words=2))
        return parsed

    def _wanted(self) -> Dict[Path, Dict[str, object]]:
        """Return the content of each ruleset file of the folder, in the order of their names."""
        wanted: Dict[Path, Dict[str, object]] = {}
        for path in sorted(self.folder.glob("*.json")):
            content = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(content, dict) or not isinstance(content.get("name"), str):
                self.logger.info("The ruleset file %s has no name.", path.name)
                raise SERulesetFileUnnamed(f"The ruleset file {path} has no name.")
            wanted[path] = content
        return wanted

    def _live(self) -> Dict[str, Dict[str, object]]:
        """Return the live rulesets of the repository by name, each read by its id."""
        listing = self._read(["api", f"repos/{self.repo}/rulesets"])
        live: Dict[str, Dict[str, object]] = {}
        if not isinstance(listing, list):
            return live
        for item in listing:
            if not isinstance(item, dict):
                continue
            full = self._read(["api", f"repos/{self.repo}/rulesets/{item['id']}"])
            if isinstance(full, dict):
                live[str(item["name"])] = full
        return live

    def _normal(self, value: object) -> object:
        """Return ``value`` with every list of rules sorted, so that order never counts."""
        if isinstance(value, dict):
            return {
                key: self._sorted_rules(item) if key == "rules" else self._normal(item) for key, item in value.items()
            }
        if isinstance(value, list):
            return [self._normal(item) for item in value]
        return value

    def _sorted_rules(self, value: object) -> object:
        """Return a list of rules sorted by its JSON text."""
        if not isinstance(value, list):
            return self._normal(value)
        return sorted([self._normal(item) for item in value], key=self._rule_key)

    def _rule_key(self, rule: object) -> str:
        """Return the sort key of one rule: its JSON text with sorted keys."""
        return json.dumps(rule, sort_keys=True)

    def _equal(self, wanted: Dict[str, object], live: Dict[str, object]) -> bool:
        """Return whether the live ruleset holds every key of the file with the same value."""
        for key, value in wanted.items():
            if self._rule_key(self._normal({key: value})) != self._rule_key(self._normal({key: live.get(key)})):
                return False
        return True

    def _write(self, method: str, path: str, file: Path, name: str) -> None:
        """Send one ruleset file to GitHub, or stop with the ruleset's name and GitHub's message."""
        result = self.gh.run(["api", "-X", method, path, "--input", str(file)])
        if result.returncode != 0:
            self.logger.info("The ruleset %s could not be written.", name)
            raise SERulesetWriteFailed(f"The ruleset {name} could not be written: {result.stderr.strip()}")
        self.logger.info("Wrote the ruleset %s.", name)

    ############################
    # Publicly Exposed Methods #
    ############################

    def apply(self) -> int:
        """Create or replace each ruleset of the folder, and report what was done.

        Returns:
            int: The exit code, 0 when every ruleset is as its file says.
        """
        live = self._live()
        base = f"repos/{self.repo}/rulesets"
        for path, wanted in self._wanted().items():
            name = str(wanted["name"])
            current = live.get(name)
            if current is None:
                if not self.dry_run:
                    self._write("POST", base, path, name)
                self.emit(f"{'would create' if self.dry_run else 'created'} {name}")
            elif self._equal(wanted, current):
                self.emit(f"unchanged {name}")
            else:
                if not self.dry_run:
                    self._write("PUT", f"{base}/{current['id']}", path, name)
                self.emit(f"{'would update' if self.dry_run else 'updated'} {name}")
        return 0

    def check(self) -> int:
        """Report one line for each ruleset that is missing, different or not active.

        Returns:
            int: 0 when every ruleset is live, equal and active, otherwise 1.
        """
        live = self._live()
        problems: List[str] = []
        for wanted in self._wanted().values():
            name = str(wanted["name"])
            current = live.get(name)
            if current is None:
                problems.append(f"The ruleset {name} is missing on GitHub.")
            elif current.get("enforcement") != "active":
                problems.append(f"The ruleset {name} is not active on GitHub.")
            elif not self._equal(wanted, current):
                problems.append(f"The ruleset {name} is different from its file.")
        for problem in problems:
            self.emit(problem)
        return 1 if problems else 0
