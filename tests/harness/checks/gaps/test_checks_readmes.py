"""A ticket that changes a folder's code has the README of that folder, and of each folder above it, checked (TKT-29).

The graph of a README is drawn from its folder's code, and a container's graph from its children's: a change in
``backend/shared/outbox/src/`` makes the graphs of ``backend/shared/outbox``, ``backend/shared`` and ``backend`` stale.
"""

from __future__ import annotations

# Standard library imports
from pathlib import Path
from typing import List

# Third-party imports
import pytest

# First-party imports
from erp_harness.checks.kinds.layout.readme_checks import ReadmeChecks


class TestChecksReadmes:
    READMES = ["backend", "backend/shared", "backend/shared/outbox", "docs/technical", ".claude/skills/readme"]

    def tree(self, tmp_path: Path) -> Path:
        for folder in ["", *self.READMES]:
            (tmp_path / folder).mkdir(parents=True, exist_ok=True)
            (tmp_path / folder / "README.md").write_text("# x\n", encoding="utf-8")
        return tmp_path

    @pytest.mark.parametrize(
        ("changed", "folders"),
        [
            (
                ["backend/shared/outbox/src/erp_outbox/outbox_store.py"],
                ["backend", "backend/shared", "backend/shared/outbox"],
            ),
            (["backend/shared/outbox/README.md"], ["backend", "backend/shared", "backend/shared/outbox"]),
            (["backend/services/sales/src/erp_sales/x.py"], ["backend"]),
            (["README.md", "docs/technical/page.md", ".claude/skills/readme/SKILL.md"], []),
        ],
        ids=["code", "readme", "folder-without-readme", "left-out"],
    )
    def test_the_readmes_above_a_changed_file_are_checked(
        self, tmp_path: Path, changed: List[str], folders: List[str]
    ) -> None:
        root = self.tree(tmp_path)
        assert ReadmeChecks().readme_folders(changed, root) == folders
