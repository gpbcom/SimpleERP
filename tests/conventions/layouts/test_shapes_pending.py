"""``SHAPES_PENDING`` names real workspace packages only, and no open package is on it."""

from __future__ import annotations

from pathlib import Path
from typing import Set

from tests.conventions.helpers import ROOT, SHAPES_PENDING, distribution_name, package_folders, shapes_pending


class TestShapesPending:
    OPEN_PACKAGES = (
        "erp-models",
        "erp-config",
        "erp-context",
        "erp-country-rules",
        "erp-lifecycle",
        "erp-logging",
        "erp-metering",
        "erp-outbox",
        "erp-testing",
        "platform",
    )

    def workspace_names(self) -> Set[str]:
        return {name for folder in package_folders(ROOT) if (name := distribution_name(folder))}

    def test_every_pending_name_is_a_workspace_package(self) -> None:
        assert sorted(SHAPES_PENDING - self.workspace_names()) == []

    def test_a_listed_package_is_pending_and_an_unlisted_one_is_not(self, tmp_path: Path) -> None:
        listed = tmp_path / "backend/pending"
        unlisted = tmp_path / "backend/sales"
        for folder, name in ((listed, "pending"), (unlisted, "sales")):
            folder.mkdir(parents=True)
            (folder / "pyproject.toml").write_text(f'[project]\nname = "{name}"\n', encoding="utf-8")
        assert shapes_pending(listed) == ("pending" in SHAPES_PENDING)
        assert not shapes_pending(unlisted)

    def test_no_open_package_is_pending(self) -> None:
        assert sorted(SHAPES_PENDING & set(self.OPEN_PACKAGES)) == []
