from __future__ import annotations

from pathlib import Path
from typing import Dict, List

import pytest

from tests.boundary.agpl_boundary_scanner import AgplBoundaryScanner
from tests.boundary.helpers import FAKE_AGPL, OWN_CODE, SOURCE_FILE, agpl_root, real_source, write


class TestAgplBoundaryScanner:
    MODELS_FILES: Dict[str, str] = {
        "backend/models/pyproject.toml": '[project]\nname = "erp-models"\nversion = "0.1.0"\n',
        "backend/models/src/erp_models/__init__.py": "",
        "backend/models/src/erp_models/ids.py": "\n".join(f"model_value_{number} = {number}" for number in range(30))
        + "\n",
        "backend/shared/common-storage-lib/pyproject.toml": (
            '[project]\nname = "common-storage-lib"\nversion = "0.1.0"\n'
        ),
        "backend/shared/common-storage-lib/src/common_storage_lib/__init__.py": "",
        "backend/shared/common-storage-lib/src/common_storage_lib/ids.py": "\n".join(
            f"library_value_{number} = {number}" for number in range(30)
        )
        + "\n",
        "backend/shared/outbox/pyproject.toml": '[project]\nname = "erp-outbox"\nversion = "0.1.0"\n',
        "backend/shared/outbox/src/erp_outbox/__init__.py": "",
    }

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

    @pytest.fixture
    def models_agpl(self, fake_agpl: Path) -> Path:
        write(fake_agpl, self.MODELS_FILES)
        return fake_agpl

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
        write(fake_agpl, {"backend/x/src/erp_devops/__init__.py": ""})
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
        inside = fake_agpl / "backend" / "devops"
        write(inside, {"src/erp_devops/invoice.py": OWN_CODE})
        assert self.scan(inside, fake_agpl) == []

    def test_a_missing_agpl_root_fails(self, closed: Path, tmp_path: Path) -> None:
        with pytest.raises(FileNotFoundError):
            self.scan(closed, tmp_path / "missing")

    def test_a_missing_closed_root_fails(self, fake_agpl: Path, tmp_path: Path) -> None:
        with pytest.raises(FileNotFoundError):
            self.scan(tmp_path / "missing", fake_agpl)

    @pytest.mark.parametrize(
        "source", ["import erp_models\n", "from erp_models.ids import CompanyId\n", "import erp_models.ids\n"]
    )
    def test_an_import_of_erp_models_is_not_an_offender(self, closed: Path, models_agpl: Path, source: str) -> None:
        write(closed, {"src/erp_devops/loader.py": source})
        assert self.scan(closed, models_agpl) == []

    @pytest.mark.parametrize("name", ["erp-models", "erp_models", "Erp.Models"])
    def test_a_dependency_on_erp_models_is_not_an_offender(self, closed: Path, models_agpl: Path, name: str) -> None:
        write(closed, {"pyproject.toml": f'[project]\nname = "erp-devops"\ndependencies = ["{name}>=0.1"]\n'})
        assert self.scan(closed, models_agpl) == []

    @pytest.mark.parametrize("name", ["erp-models", "erp_models", "Erp.Models"])
    def test_a_workspace_source_naming_erp_models_is_not_an_offender(
        self, closed: Path, models_agpl: Path, name: str
    ) -> None:
        write(
            closed,
            {
                "pyproject.toml": (
                    '[project]\nname = "erp-devops"\ndependencies = []\n'
                    f'[tool.uv.sources]\n"{name}" = {{ workspace = true }}\n'
                )
            },
        )
        assert self.scan(closed, models_agpl) == []

    def test_an_import_of_another_agpl_package_is_still_reported_with_erp_models_allowed(
        self, closed: Path, models_agpl: Path
    ) -> None:
        write(closed, {"src/erp_devops/loader.py": "import erp_models\nfrom erp_outbox.relay import Relay\n"})
        assert self.scan(closed, models_agpl) == ["src/erp_devops/loader.py: imports the AGPL package erp_outbox."]

    def test_a_dependency_on_another_agpl_project_is_still_reported_with_erp_models_allowed(
        self, closed: Path, models_agpl: Path
    ) -> None:
        write(
            closed,
            {"pyproject.toml": '[project]\nname = "erp-devops"\ndependencies = ["erp-models", "erp-outbox"]\n'},
        )
        assert self.scan(closed, models_agpl) == [
            "pyproject.toml: depends on the AGPL project erp-outbox (backend/shared/outbox/pyproject.toml)."
        ]

    def test_a_whole_file_copy_of_an_erp_models_file_is_still_an_offender(
        self, closed: Path, models_agpl: Path
    ) -> None:
        text = self.MODELS_FILES["backend/models/src/erp_models/ids.py"]
        write(closed, {"src/erp_devops/ids.py": text})
        assert self.scan(closed, models_agpl) == [
            "src/erp_devops/ids.py: is a copy of the AGPL file backend/models/src/erp_models/ids.py."
        ]

    def test_twenty_copied_lines_of_an_erp_models_file_are_still_an_offender(
        self, closed: Path, models_agpl: Path
    ) -> None:
        lines = self.MODELS_FILES["backend/models/src/erp_models/ids.py"].splitlines()
        write(closed, {"src/erp_devops/mixed.py": OWN_CODE + "\n".join(lines[3:23]) + "\n" + OWN_CODE})
        assert self.scan(closed, models_agpl) == [
            "src/erp_devops/mixed.py: copies 20 consecutive lines from the AGPL file "
            "backend/models/src/erp_models/ids.py."
        ]

    @pytest.mark.parametrize(
        "source",
        [
            "import common_storage_lib\n",
            "from common_storage_lib.database.database import Database\n",
            "import common_storage_lib.tables.devops\n",
        ],
    )
    def test_an_import_of_common_storage_lib_is_not_an_offender(
        self, closed: Path, models_agpl: Path, source: str
    ) -> None:
        write(closed, {"src/erp_devops/loader.py": source})
        assert self.scan(closed, models_agpl) == []

    @pytest.mark.parametrize("name", ["common-storage-lib", "common_storage_lib", "Common.Storage.Lib"])
    def test_a_dependency_on_common_storage_lib_is_not_an_offender(
        self, closed: Path, models_agpl: Path, name: str
    ) -> None:
        write(closed, {"pyproject.toml": f'[project]\nname = "erp-devops"\ndependencies = ["{name}>=0.1"]\n'})
        assert self.scan(closed, models_agpl) == []

    def test_a_workspace_source_naming_common_storage_lib_is_not_an_offender(
        self, closed: Path, models_agpl: Path
    ) -> None:
        write(
            closed,
            {
                "pyproject.toml": (
                    '[project]\nname = "erp-devops"\ndependencies = []\n'
                    "[tool.uv.sources]\ncommon-storage-lib = { workspace = true }\n"
                )
            },
        )
        assert self.scan(closed, models_agpl) == []

    def test_an_import_of_the_outbox_is_still_reported_with_common_storage_lib_allowed(
        self, closed: Path, models_agpl: Path
    ) -> None:
        write(closed, {"src/erp_devops/loader.py": "import common_storage_lib\nfrom erp_outbox.relay import Relay\n"})
        assert self.scan(closed, models_agpl) == ["src/erp_devops/loader.py: imports the AGPL package erp_outbox."]

    def test_a_dependency_on_erp_outbox_is_still_refused_with_common_storage_lib_allowed(
        self, closed: Path, models_agpl: Path
    ) -> None:
        write(
            closed,
            {
                "pyproject.toml": (
                    '[project]\nname = "erp-devops"\n'
                    'dependencies = ["erp-models", "common-storage-lib", "erp-outbox"]\n'
                )
            },
        )
        assert self.scan(closed, models_agpl) == [
            "pyproject.toml: depends on the AGPL project erp-outbox (backend/shared/outbox/pyproject.toml)."
        ]

    def test_a_whole_file_copy_of_a_common_storage_lib_file_is_still_an_offender(
        self, closed: Path, models_agpl: Path
    ) -> None:
        relative = "backend/shared/common-storage-lib/src/common_storage_lib/ids.py"
        write(closed, {"src/erp_devops/ids.py": self.MODELS_FILES[relative]})
        assert self.scan(closed, models_agpl) == [f"src/erp_devops/ids.py: is a copy of the AGPL file {relative}."]

    def test_the_allowed_packages_are_the_closed_service_erp_models_and_common_storage_lib(self) -> None:
        assert frozenset({"erp_devops", "erp_models", "common_storage_lib"}) == AgplBoundaryScanner.ALLOWED_PACKAGES

    def test_the_allowed_projects_are_erp_models_and_common_storage_lib(self) -> None:
        assert frozenset({"erp-models", "common-storage-lib"}) == AgplBoundaryScanner.ALLOWED_PROJECTS
