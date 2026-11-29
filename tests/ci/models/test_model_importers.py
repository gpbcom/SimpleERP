"""``backend/models/importers.yaml`` maps each module of ``erp_models`` to the packages that import it (D576, Q3b).

CI's change selection and the start rule read it, so the committed file must match the imports of the workspace.
"""

from __future__ import annotations

# Standard library imports
import subprocess
import sys
from pathlib import Path
from typing import ClassVar, Dict, List

# Third-party imports
import pytest

# First-party imports
from erp_ci.changes.change_discovery import ChangeDiscovery
from erp_ci.models.model_importers import ModelImporters
from tests.ci.models.helpers import BILLING, SALES, SOURCE, write_workspace


class TestModelImporters:
    ROOT: ClassVar[Path] = Path(__file__).resolve().parents[3]
    SCRIPT: ClassVar[Path] = ROOT / ".github" / "scripts" / "models" / "importers.py"

    def importers(self, root: Path) -> Dict[str, List[str]]:
        return ModelImporters(ChangeDiscovery(root)).importers()

    def run(self, root: Path, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(self.SCRIPT), *args, "--root", str(root)],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_the_committed_file_matches_the_imports_of_the_workspace(self) -> None:
        importers = ModelImporters(ChangeDiscovery(self.ROOT))
        assert importers.is_fresh(), f"{ModelImporters.FILE} is stale: run {ModelImporters.WRITE_COMMAND}"

    def test_every_module_of_erp_models_is_listed(self) -> None:
        listed = ModelImporters(ChangeDiscovery(self.ROOT)).importers()
        on_disk = sorted(
            path.relative_to(self.ROOT / ModelImporters.SOURCE).as_posix()
            for path in (self.ROOT / ModelImporters.SOURCE).rglob("*.py")
            if "__pycache__" not in path.parts
        )
        assert sorted(listed) == on_disk
        text = (self.ROOT / ModelImporters.FILE).read_text(encoding="utf-8")
        assert all(f"\n  {module}: [" in text for module in on_disk)

    def test_a_new_import_adds_its_package_to_the_module(self, tmp_path: Path) -> None:
        root = write_workspace(tmp_path, {})
        assert self.importers(root)["ids/company_id.py"] == []
        write_workspace(
            root, {f"{BILLING}/src/erp_billing/ids.py": "from erp_models.ids.company_id import CompanyId\n"}
        )
        assert self.importers(root)["ids/company_id.py"] == ["billing"]

    @pytest.mark.parametrize(
        ("module", "packages"),
        [
            ("money/money.py", ["sales"]),
            ("money/__init__.py", ["sales"]),
            ("base/erp_model.py", ["sales"]),
            ("events/envelope.py", ["erp-outbox"]),
            ("events/stamps.py", ["erp-outbox"]),
            ("__init__.py", ["billing", "erp-outbox", "sales"]),
            ("paging/cursor_page.py", ["billing"]),
            ("ids/company_id.py", []),
        ],
        ids=["direct", "re-exported", "used-by-an-imported-module", "imported", "relative", "root", "tests", "nobody"],
    )
    def test_a_module_lists_every_package_that_runs_it(self, tmp_path: Path, module: str, packages: List[str]) -> None:
        assert self.importers(write_workspace(tmp_path, {}))[module] == packages

    def test_imports_from_inside_the_models_library_make_no_importer(self, tmp_path: Path) -> None:
        importers = self.importers(write_workspace(tmp_path, {}))
        assert all("erp-models" not in names for names in importers.values())

    def test_write_then_check_passes_and_a_new_import_makes_it_stale(self, tmp_path: Path) -> None:
        root = write_workspace(tmp_path, {})
        written = self.run(root, "write")
        assert written.returncode == 0, written.stderr
        text = (root / ModelImporters.FILE).read_text(encoding="utf-8")
        assert text.startswith("# The workspace packages that import each module of erp_models.")
        assert "\n  paging/cursor_page.py: [billing]\n" in text
        assert self.run(root, "check").returncode == 0
        write_workspace(root, {f"{SALES}/src/erp_sales/ids.py": "import erp_models.ids.company_id\n"})
        stale = self.run(root, "check")
        assert stale.returncode == 1
        assert ModelImporters.WRITE_COMMAND in stale.stdout

    def test_a_tree_without_the_map_is_stale_and_a_bad_argument_exits_with_two(self, tmp_path: Path) -> None:
        root = write_workspace(tmp_path, {})
        assert self.run(root, "check").returncode == 1
        assert self.run(root, "bogus").returncode == 2

    def test_the_map_is_the_same_written_twice(self, tmp_path: Path) -> None:
        root = write_workspace(tmp_path, {})
        first = ModelImporters(ChangeDiscovery(root)).render()
        assert ModelImporters(ChangeDiscovery(root)).render() == first
        assert (root / SOURCE).is_dir()
