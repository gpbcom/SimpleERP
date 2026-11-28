"""Resolve the IDs of SimpleERP's specification pages to their files, and back.

An ID is written as the page titles write it: ``UC-F6-01``, ``S-F6-L01``, ``BR-F6-01``, ``E-F6-01``, ``FL-F6-01``
(feature number not padded), ``REQ-T01-01``, ``S-T01-01``, ``UC-SC01-01`` (padded), ``D438``, ``D9``. Its page file
name starts with the same parts in lower case, the feature number padded to two digits: ``uc-f06-01-<slug>.md``,
``req-t01-01-<slug>.md``, ``d09-<slug>.md``.

Usage, from the repository root: ``python3 .claude/skills/ticket/scripts/spec_ids.py <ID>...`` prints the page of each
ID, or ``unknown`` and exits 1. The work is ``SpecIdsCommand`` of ``erp_harness.specs``.
"""

from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
    from erp_harness.specs.commands.spec_ids_command import SpecIdsCommand

    sys.exit(SpecIdsCommand().main(sys.argv[1:]))
