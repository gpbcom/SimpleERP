"""A changed module of ``erp_models`` selects only the packages that import it (D576, Q3b).

The importers are read from the imports of the tree the detector is given, the pull request's own, so that a new
import counts at once. A module every package imports, and any other path of ``backend/models/``, still select
everything.
"""

from __future__ import annotations

# Standard library imports
from pathlib import Path
from typing import Dict, List

# Third-party imports
import pytest

# First-party imports
from erp_ci.changes.change_discovery import ChangeDiscovery
from erp_ci.models.model_importers import ModelImporters
from tests.ci.detect_changes.helpers import (
    IMAGES_KEY,
    PACKAGES_KEY,
    REPOSITORY_KEY,
    SERVICES_KEY,
    compact,
    outputs,
    run_detector,
)
from tests.ci.models.helpers import BILLING, LOGGING, MODELS, OUTBOX, SALES, SOURCE, write_workspace


class TestModelChanges:
    ALL_SERVICES: List[str] = sorted([BILLING, SALES])
    ALL_PACKAGES: List[str] = sorted([MODELS, LOGGING, OUTBOX])

    def detect(self, root: Path, changed: List[str], extra: Dict[str, str]) -> Dict[str, str]:
        result = run_detector(write_workspace(root, extra), changed)
        assert result.returncode == 0, result.stderr
        return outputs(result)

    def images(self, *folders: str) -> str:
        return compact([{"folder": folder, "name": folder.rsplit("/", 1)[-1]} for folder in sorted(folders)])

    @pytest.mark.parametrize(
        ("path", "services", "packages"),
        [
            (f"{SOURCE}/money/money.py", [SALES], [MODELS]),
            (f"{MODELS}/tests/money/test_money.py", [SALES], [MODELS]),
            (f"{SOURCE}/events/stamps.py", [SALES], [MODELS, OUTBOX]),
            (f"{MODELS}/tests/events/envelope/test_envelope_fields.py", [SALES], [MODELS, OUTBOX]),
            (f"{SOURCE}/paging/cursor_page.py", [BILLING], [MODELS]),
            (f"{SOURCE}/ids/company_id.py", [], [MODELS]),
        ],
        ids=["importer", "mirrored-test", "dependent", "test-folder", "new-layout", "nobody"],
    )
    def test_a_model_module_selects_its_importers_their_dependents_and_their_images(
        self, tmp_path: Path, path: str, services: List[str], packages: List[str]
    ) -> None:
        values = self.detect(tmp_path, [path], {})
        assert values[SERVICES_KEY] == compact(services)
        assert values[PACKAGES_KEY] == compact(packages)
        assert values[IMAGES_KEY] == self.images(*services)

    @pytest.mark.parametrize(
        "path",
        [
            f"{SOURCE}/__init__.py",
            f"{SOURCE}/base/erp_model.py",
            f"{SOURCE}/exceptions/se_error.py",
            f"{SOURCE}/catalogs/yaml_catalog.py",
            f"{SOURCE}/gone/removed.py",
            f"{MODELS}/tests/conftest.py",
            f"{MODELS}/pyproject.toml",
            f"{MODELS}/importers.yaml",
        ],
        ids=["root", "base", "base-exceptions", "yaml-catalog", "deleted", "unmapped-test", "manifest", "map"],
    )
    def test_a_broad_unknown_or_other_models_path_selects_everything(self, tmp_path: Path, path: str) -> None:
        values = self.detect(tmp_path, [path], {})
        assert values[SERVICES_KEY] == compact(self.ALL_SERVICES)
        assert values[PACKAGES_KEY] == compact(self.ALL_PACKAGES)

    def test_a_new_import_in_the_tree_selects_its_package_at_once(self, tmp_path: Path) -> None:
        extra = {f"{BILLING}/src/erp_billing/ids.py": "from erp_models.ids import company_id\n"}
        values = self.detect(tmp_path, [f"{SOURCE}/ids/company_id.py"], extra)
        assert values[SERVICES_KEY] == compact([BILLING])
        assert values[IMAGES_KEY] == self.images(BILLING)

    def test_a_python_change_that_leaves_the_map_stale_runs_the_repository_tests(self, tmp_path: Path) -> None:
        extra = {f"{BILLING}/src/erp_billing/ids.py": "from erp_models.ids import company_id\n"}
        values = self.detect(tmp_path, [f"{BILLING}/src/erp_billing/ids.py"], extra)
        assert values[SERVICES_KEY] == compact([BILLING])
        assert values[REPOSITORY_KEY] == "true"

    def test_a_python_change_that_keeps_the_map_fresh_runs_no_repository_test(self, tmp_path: Path) -> None:
        root = write_workspace(tmp_path, {})
        ModelImporters(ChangeDiscovery(root)).write()
        values = self.detect(root, [f"{SALES}/src/erp_sales/app.py"], {})
        assert values[SERVICES_KEY] == compact([SALES])
        assert values[REPOSITORY_KEY] == "false"
