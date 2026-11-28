"""Apply the rulesets of ``.github/rulesets`` to GitHub and check them (D441, BR-F25-07).

Usage:
    python3 .github/scripts/repository/rulesets.py apply --repo <owner/name> [--folder <dir>] [--dry-run]
    python3 .github/scripts/repository/rulesets.py check --repo <owner/name> [--folder <dir>]

``apply`` reads every ``*.json`` of the folder and lists the rulesets the repository holds. It creates a ruleset that
is missing and replaces, by its id, one that differs from its file, comparing only the keys of the file and the
``rules`` without regard to their order. A ruleset no file names is never touched. With ``--dry-run`` it says what it
would do and writes nothing. Running it again does nothing twice.

``check`` prints nothing and exits 0 when every file's ruleset is live, equal and active. Otherwise it prints one line
for each ruleset that fails and exits 1. It makes no write.
The work is ``RulesetsCommand`` of ``erp_ci.repository``.
"""

from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from erp_ci.repository.commands.rulesets_command import RulesetsCommand

    sys.exit(RulesetsCommand().main(sys.argv[1:]))
