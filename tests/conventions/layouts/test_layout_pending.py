"""``LAYOUT_PENDING`` names real workspace packages only, and tells a package not converted to D576 from one that is.

The list exists during the migration only (T1.37 to T1.44): each ticket that converts a package removes its name, so
a name left behind after its package moved or was renamed fails here instead of silently skipping a rule.
"""

from __future__ import annotations

from pathlib import Path
from typing import Set

import pytest

from tests.conventions.helpers import LAYOUT_PENDING, ROOT, distribution_name, layout_pending, package_folders


class TestLayoutPending:
    def workspace_names(self) -> Set[str]:
        return {name for folder in package_folders(ROOT) if (name := distribution_name(folder))}

    def test_every_pending_name_is_a_workspace_package(self) -> None:
        assert sorted(LAYOUT_PENDING - self.workspace_names()) == []

    @pytest.mark.skipif(not LAYOUT_PENDING, reason="LAYOUT_PENDING is empty: no package is left to use as the example.")
    def test_a_listed_package_is_pending_and_an_unlisted_one_is_not(self, tmp_path: Path) -> None:
        listed_name = sorted(LAYOUT_PENDING)[0]
        listed = tmp_path / f"backend/services/{listed_name}"
        unlisted = tmp_path / "backend/sales"
        for folder, name in ((listed, listed_name), (unlisted, "sales")):
            folder.mkdir(parents=True)
            (folder / "pyproject.toml").write_text(f'[project]\nname = "{name}"\n', encoding="utf-8")
        assert layout_pending(listed)
        assert not layout_pending(unlisted)

    def test_a_folder_without_a_manifest_is_not_pending(self, tmp_path: Path) -> None:
        assert not layout_pending(tmp_path)
