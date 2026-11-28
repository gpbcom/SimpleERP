"""Every import sits under the comment of its own group (AGENT.md, Imports)."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar, List

import pytest

from tests.conventions.helpers import ROOT
from tests.conventions.imports.import_group_scanner import ImportGroupScanner


class TestImportGroups:
    FUTURE: ClassVar[str] = "from __future__ import annotations\n\n"
    GOOD: ClassVar[str] = (
        "# Standard library imports\nimport json\nfrom typing import List\n\n"
        "# Third-party imports\nfrom pydantic import BaseModel\n\n"
        "# First-party imports\nfrom erp_models.money.money import Money\nfrom tests.conventions.helpers import ROOT\n"
    )

    def scan(self, root: Path, text: str) -> List[str]:
        (root / "module.py").write_text(self.FUTURE + text, encoding="utf-8")
        return ImportGroupScanner(root).misplaced_imports()

    def test_every_import_of_the_repository_is_under_its_own_group(self) -> None:
        assert not ImportGroupScanner(ROOT).misplaced_imports()

    def test_imports_under_their_own_groups_pass(self, tmp_path: Path) -> None:
        assert self.scan(tmp_path, self.GOOD) == []

    def test_a_file_without_group_comments_is_not_judged(self, tmp_path: Path) -> None:
        assert self.scan(tmp_path, "import json\n\nfrom pydantic import BaseModel\n") == []

    @pytest.mark.parametrize(
        ("text", "line", "group"),
        [
            ("# Third-party imports\nfrom erp_models.money.money import Money\n", 4, ImportGroupScanner.FIRST_PARTY),
            (
                "# Standard library imports\nimport json\nfrom pydantic import BaseModel\n",
                5,
                ImportGroupScanner.THIRD_PARTY,
            ),
            ("# First-party imports\nimport re\n", 4, ImportGroupScanner.STANDARD),
            ("import json\n\n# Third-party imports\nfrom pydantic import BaseModel\n", 3, ImportGroupScanner.STANDARD),
            ("# Third-party imports\nfrom . import sibling\n", 4, ImportGroupScanner.FIRST_PARTY),
        ],
        ids=[
            "workspace-package-as-third-party",
            "third-party-as-standard",
            "standard-as-first-party",
            "no-comment",
            "relative",
        ],
    )
    def test_an_import_under_another_group_is_found(self, tmp_path: Path, text: str, line: int, group: str) -> None:
        assert self.scan(tmp_path, text) == [f"module.py:{line}: belongs under {group}"]

    def test_a_module_not_installed_is_third_party_unless_the_repository_holds_it(self, tmp_path: Path) -> None:
        (tmp_path / "harness_script.py").write_text("", encoding="utf-8")
        text = "# Third-party imports\nimport not_installed_anywhere\n\n# First-party imports\nimport harness_script\n"
        assert self.scan(tmp_path, text) == []
