"""Apply the rulesets of ``.github/rulesets`` to GitHub and check them (D441, BR-F25-07)."""

from __future__ import annotations

# Standard library imports
import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Union

USAGE = """Apply the rulesets of .github/rulesets to GitHub and check them (D441, BR-F25-07).

Usage:
    python3 .github/scripts/rulesets.py apply --repo <owner/name> [--folder <dir>] [--dry-run]
    python3 .github/scripts/rulesets.py check --repo <owner/name> [--folder <dir>]

``apply`` reads every ``*.json`` of the folder and lists the rulesets the repository holds. It creates a ruleset that
is missing and replaces, by its id, one that differs from its file, comparing only the keys of the file and the
``rules`` without regard to their order. A ruleset no file names is never touched. With ``--dry-run`` it says what it
would do and writes nothing. Running it again does nothing twice.

``check`` prints nothing and exits 0 when every file's ruleset is live, equal and active. Otherwise it prints one line
for each ruleset that fails and exits 1. It makes no write.
"""

Json = Union[None, bool, int, float, str, List["Json"], Dict[str, "Json"]]


class RulesetSync:
    """The rulesets of a folder, compared with the ones a repository holds on GitHub, through ``gh``.

    Attributes:
        repo (str): The repository, ``owner/name``.
        folder (Path): The folder of the ruleset files.
        dry_run (bool): Whether ``apply`` leaves GitHub unchanged.
    """

    def __init__(self, repo: str, folder: Path, dry_run: bool = False) -> None:
        """Initialise the synchroniser of one repository.

        Args:
            repo (str): The repository, ``owner/name``.
            folder (Path): The folder of the ruleset files.
            dry_run (bool): Whether ``apply`` makes no write.
        """
        self.repo = repo
        self.folder = folder
        self.dry_run = dry_run

    ############################
    # Internal Helpers Methods #
    ############################

    def _gh(self, args: List[str]) -> subprocess.CompletedProcess[str]:
        """Run ``gh`` with ``args`` and return the finished process, whatever its exit code."""
        return subprocess.run(["gh", *args], capture_output=True, text=True, check=False)

    def _read(self, args: List[str]) -> Json:
        """Run a read-only ``gh`` call and return its JSON answer, or stop with GitHub's message."""
        result = self._gh(args)
        if result.returncode != 0:
            raise SystemExit(f"gh {' '.join(args[:2])} failed: {result.stderr.strip()}")
        parsed: Json = json.loads(result.stdout)
        return parsed

    def _wanted(self) -> Dict[Path, Dict[str, Json]]:
        """Return the content of each ruleset file of the folder, in the order of their names."""
        wanted: Dict[Path, Dict[str, Json]] = {}
        for path in sorted(self.folder.glob("*.json")):
            content = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(content, dict) or not isinstance(content.get("name"), str):
                raise SystemExit(f"The ruleset file {path} has no name.")
            wanted[path] = content
        return wanted

    def _live(self) -> Dict[str, Dict[str, Json]]:
        """Return the live rulesets of the repository by name, each read by its id."""
        listing = self._read(["api", f"repos/{self.repo}/rulesets"])
        live: Dict[str, Dict[str, Json]] = {}
        if not isinstance(listing, list):
            return live
        for item in listing:
            if not isinstance(item, dict):
                continue
            full = self._read(["api", f"repos/{self.repo}/rulesets/{item['id']}"])
            if isinstance(full, dict):
                live[str(item["name"])] = full
        return live

    def _normal(self, value: Json) -> Json:
        """Return ``value`` with every list of rules sorted, so that order never counts."""
        if isinstance(value, dict):
            return {
                key: self._sorted_rules(item) if key == "rules" else self._normal(item) for key, item in value.items()
            }
        if isinstance(value, list):
            return [self._normal(item) for item in value]
        return value

    def _sorted_rules(self, value: Json) -> Json:
        """Return a list of rules sorted by its JSON text."""
        if not isinstance(value, list):
            return self._normal(value)
        return sorted([self._normal(item) for item in value], key=self._rule_key)

    def _rule_key(self, rule: Json) -> str:
        """Return the sort key of one rule: its JSON text with sorted keys."""
        return json.dumps(rule, sort_keys=True)

    def _equal(self, wanted: Dict[str, Json], live: Dict[str, Json]) -> bool:
        """Return whether the live ruleset holds every key of the file with the same value."""
        for key, value in wanted.items():
            if self._rule_key(self._normal({key: value})) != self._rule_key(self._normal({key: live.get(key)})):
                return False
        return True

    def _write(self, method: str, path: str, file: Path, name: str) -> None:
        """Send one ruleset file to GitHub, or stop with the ruleset's name and GitHub's message."""
        result = self._gh(["api", "-X", method, path, "--input", str(file)])
        if result.returncode != 0:
            print(f"The ruleset {name} could not be written: {result.stderr.strip()}", file=sys.stderr)
            raise SystemExit(1)

    ############################
    # Publicly Exposed Methods #
    ############################

    def apply(self) -> int:
        """Create or replace each ruleset of the folder, and print what was done.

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
                print(f"{'would create' if self.dry_run else 'created'} {name}")
            elif self._equal(wanted, current):
                print(f"unchanged {name}")
            else:
                if not self.dry_run:
                    self._write("PUT", f"{base}/{current['id']}", path, name)
                print(f"{'would update' if self.dry_run else 'updated'} {name}")
        return 0

    def check(self) -> int:
        """Print one line for each ruleset that is missing, different or not active.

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
            print(problem)
        return 1 if problems else 0


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Apply or check the rulesets of the folder."""
    parser = argparse.ArgumentParser(description=USAGE.splitlines()[0])
    parser.add_argument("command", choices=["apply", "check"])
    parser.add_argument("--repo", required=True)
    parser.add_argument("--folder", type=Path, default=Path(__file__).resolve().parents[1] / "rulesets")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    sync = RulesetSync(args.repo, args.folder, args.dry_run)
    return sync.apply() if args.command == "apply" else sync.check()


if __name__ == "__main__":
    sys.exit(main())
