from __future__ import annotations

from pathlib import Path
from typing import List

import pytest

from tests.boundary.agpl_boundary_scanner import AgplBoundaryScanner
from tests.boundary.helpers import FAKE_AGPL, OWN_CODE, SOURCE_FILE, agpl_root, real_source, write


class TestAgplBoundaryScanner:
    @pytest.fixture
    def fake_agpl(self, tmp_path: Path) -> Path:
        root = tmp_path / "agpl"
        write(root, FAKE_AGPL)
        return root

    @pytest.fixture
    def closed(self, tmp_path: Path) -> Path:
        root = tmp_path / "closed"
        root.mkdir()
        return root

    def scan(self, closed: Path, agpl: Path) -> List[str]:
        return AgplBoundaryScanner(closed, agpl).offenders()

    @pytest.mark.parametrize("use_real_root", [False, True])
    def test_code_written_for_the_closed_service_is_not_an_offender(
        self, closed: Path, fake_agpl: Path, use_real_root: bool
    ) -> None:
        agpl = agpl_root() if use_real_root else fake_agpl
        assert agpl is not None
        write(closed, {"src/erp_devops/invoice.py": OWN_CODE, "src/erp_devops/__init__.py": ""})
        write(closed, {"src/erp_devops/one_line/__init__.py": '"""One line."""\n'})
        assert self.scan(closed, agpl) == []

    def test_a_file_copied_byte_for_byte_from_a_simpleerp_source_is_an_offender(self, closed: Path) -> None:
        agpl = agpl_root()
        assert agpl is not None
        write(closed, {"src/erp_devops/factory.py": real_source()})
        offenders = self.scan(closed, agpl)
        assert offenders
        assert "src/erp_devops/factory.py" in offenders[0]
        assert SOURCE_FILE in offenders[0]

    def test_a_copied_file_reindented_with_blank_lines_is_still_an_offender(self, closed: Path) -> None:
        agpl = agpl_root()
        assert agpl is not None
        altered = "\n\n".join("        " + line for line in real_source().splitlines())
        write(closed, {"src/erp_devops/factory.py": altered})
        offenders = self.scan(closed, agpl)
        assert offenders
        assert SOURCE_FILE in offenders[0]

    def test_twenty_copied_consecutive_lines_among_its_own_are_an_offender(self, closed: Path) -> None:
        agpl = agpl_root()
        assert agpl is not None
        lines = [line for line in real_source().splitlines() if line.strip()]
        assert len(lines) >= 25
        mixed = OWN_CODE + "\n".join(lines[2:22]) + "\n" + OWN_CODE.replace("Invoice", "Bill")
        write(closed, {"src/erp_devops/mixed.py": mixed})
        offenders = self.scan(closed, agpl)
        assert offenders
        assert "src/erp_devops/mixed.py" in offenders[0]
        assert SOURCE_FILE in offenders[0]

    def test_nineteen_copied_lines_are_not_an_offender(self, closed: Path, fake_agpl: Path) -> None:
        shared = "\n".join(f"value_{number} = {number}" for number in range(19))
        write(fake_agpl, {"src/shared.py": shared + "\nagpl_only = 1\n"})
        write(closed, {"src/erp_devops/own.py": shared + "\nclosed_only = 2\n"})
        assert self.scan(closed, fake_agpl) == []

    def test_an_import_of_an_agpl_package_is_an_offender(self, closed: Path, fake_agpl: Path) -> None:
        write(
            closed,
            {"src/erp_devops/loader.py": "from erp_config.loading.app_config_loader import AppConfigLoader\n"},
        )
        offenders = self.scan(closed, fake_agpl)
        assert len(offenders) == 1
        assert "src/erp_devops/loader.py" in offenders[0]
        assert "erp_config" in offenders[0]

    def test_a_plain_import_of_an_agpl_package_is_an_offender(self, closed: Path, fake_agpl: Path) -> None:
        write(closed, {"src/erp_devops/loader.py": "import erp_config.loading\n"})
        assert len(self.scan(closed, fake_agpl)) == 1

    def test_an_import_of_the_closed_services_own_package_is_not_an_offender(
        self, closed: Path, fake_agpl: Path
    ) -> None:
        write(fake_agpl, {"backend/services/x/src/erp_devops/__init__.py": ""})
        write(closed, {"src/erp_devops/loader.py": "from erp_devops.invoice import Invoice\n"})
        assert self.scan(closed, fake_agpl) == []

    def test_a_dependency_on_an_agpl_project_is_an_offender(self, closed: Path, fake_agpl: Path) -> None:
        write(closed, {"pyproject.toml": '[project]\nname = "erp-devops"\ndependencies = ["erp-config>=0.1"]\n'})
        offenders = self.scan(closed, fake_agpl)
        assert len(offenders) == 1
        assert "pyproject.toml" in offenders[0]
        assert "erp-config" in offenders[0]

    def test_a_workspace_source_naming_an_agpl_project_is_an_offender(self, closed: Path, fake_agpl: Path) -> None:
        write(
            closed,
            {
                "pyproject.toml": (
                    '[project]\nname = "erp-devops"\ndependencies = []\n'
                    "[tool.uv.sources]\nerp_config = { workspace = true }\n"
                )
            },
        )
        assert len(self.scan(closed, fake_agpl)) == 1

    def test_a_dependency_on_a_third_party_project_is_not_an_offender(self, closed: Path, fake_agpl: Path) -> None:
        write(closed, {"pyproject.toml": '[project]\nname = "erp-devops"\ndependencies = ["fastapi>=0.1"]\n'})
        assert self.scan(closed, fake_agpl) == []

    def test_the_closed_folder_inside_the_agpl_tree_is_left_out(self, fake_agpl: Path) -> None:
        inside = fake_agpl / "backend" / "services" / "devops"
        write(inside, {"src/erp_devops/invoice.py": OWN_CODE})
        assert self.scan(inside, fake_agpl) == []

    def test_a_missing_agpl_root_fails(self, closed: Path, tmp_path: Path) -> None:
        with pytest.raises(FileNotFoundError):
            self.scan(closed, tmp_path / "missing")

    def test_a_missing_closed_root_fails(self, fake_agpl: Path, tmp_path: Path) -> None:
        with pytest.raises(FileNotFoundError):
            self.scan(tmp_path / "missing", fake_agpl)
