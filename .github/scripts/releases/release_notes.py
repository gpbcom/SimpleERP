"""Write what a release delivers to master: changelog, release notes and test reports (TKT-26).

Usage:
    python3 .github/scripts/releases/release_notes.py version [--requested <x.y.z>] [--root <repo root>]
    python3 .github/scripts/releases/release_notes.py write --version <x.y.z> --reports <dir> [--root <repo root>]
        [--date <yyyy-mm-dd>]

``version`` prints ``version=<x.y.z>``: the requested one, or the next minor version after the last ``v*`` tag
(``0.1.0`` when there is none). It exits 1 when the tag already exists and 2 on a malformed version.

``write`` compares ``HEAD`` with the previous release (the last ``v*`` tag, else ``origin/master``, else the first
commit) and writes, from the repository and the CI test reports only:

- ``CHANGELOG.md``: a new section on top, one line per commit of each pull request merged since, grouped by kind;
- ``docs/releases/v<x.y.z>/RELEASE_NOTES.md``: the tickets delivered (with the features, use cases, business rules and
  requirements their ``TICKET.md`` links), the test summary, the changes by kind;
- ``docs/releases/v<x.y.z>/TEST_REPORT.md``: one row per test suite (passed, failed, skipped, time) and the overall
  verdict, from the JUnit XML and the logs that CI uploads as ``test-report-*`` artifacts;
- ``docs/releases/v<x.y.z>/tests/``: those raw reports.

It exits 1, writing nothing, when ``--reports`` holds no report: a release never reaches master without its tests.
The work is ``ReleaseNotesCommand`` of ``erp_ci.releases``.
"""

from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from erp_ci.releases.commands.release_notes_command import ReleaseNotesCommand

    sys.exit(ReleaseNotesCommand().main(sys.argv[1:]))
