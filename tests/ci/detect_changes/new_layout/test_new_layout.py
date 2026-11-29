"""The detector finds a service in either layout: ``backend/services/<name>/`` (D438) or ``backend/<name>/`` (D576).

While the services move (T1.37 to T1.44), both layouts coexist in one tree: a ``backend/<name>/`` folder is a service
when it holds a ``Dockerfile`` and a ``pyproject.toml``, and ``backend/models``, ``backend/shared`` and
``backend/services`` never are.
"""

from __future__ import annotations

# Standard library imports
import json
from pathlib import Path
from typing import ClassVar, Dict, List

# Third-party imports
import pytest

# First-party imports
from erp_ci.changes.change_discovery import ChangeDiscovery
from tests.ci.detect_changes.helpers import (
    ALL_TYPESCRIPT,
    IMAGES_KEY,
    PACKAGES_KEY,
    REPOSITORY_KEY,
    SALES,
    SERVICES_KEY,
    TYPESCRIPT_KEY,
    compact,
    outputs,
    run_detector,
    write_repo,
)


class TestNewLayout:
    BILLING: ClassVar[str] = "backend/billing"
    FILES: ClassVar[Dict[str, str]] = {
        "backend/billing/pyproject.toml": "[project]\nname = 'billing'\n",
        "backend/billing/Dockerfile": "FROM scratch\n",
        "backend/drafts/pyproject.toml": "[project]\nname = 'drafts'\n",
        "backend/shared/Dockerfile": "FROM scratch\n",
        "backend/shared/pyproject.toml": "[project]\nname = 'not-a-service'\n",
        "backend/_template/Dockerfile": "FROM scratch\n",
        "backend/_template/pyproject.toml": "[project]\nname = 'template'\n",
        "backend/README.md": "Back end.\n",
    }

    def tree(self, root: Path) -> Path:
        write_repo(root)
        for relative, content in self.FILES.items():
            path = root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        return root

    def detect(self, root: Path, changed: List[str], *args: str) -> Dict[str, str]:
        result = run_detector(self.tree(root), changed, *args)
        assert result.returncode == 0, result.stderr
        return outputs(result)

    def test_both_layouts_are_listed_as_services_and_images(self, tmp_path: Path) -> None:
        values = self.detect(tmp_path, [], "--all")
        services = json.loads(values[SERVICES_KEY])
        assert services == sorted([self.BILLING, SALES, "backend/services/stock"])
        folders = [image["folder"] for image in json.loads(values[IMAGES_KEY])]
        assert self.BILLING in folders
        assert SALES in folders

    def test_a_folder_of_backend_without_a_dockerfile_or_a_library_is_no_service(self, tmp_path: Path) -> None:
        discovery = ChangeDiscovery(self.tree(tmp_path))
        assert "backend/drafts" not in discovery.services()
        assert "backend/shared" not in discovery.services()
        assert "backend/_template" not in discovery.images()

    @pytest.mark.parametrize("path", ["backend/billing/src/erp_billing/api/app.py", "backend/billing/Dockerfile"])
    def test_a_change_in_a_new_layout_service_selects_it_and_its_image(self, tmp_path: Path, path: str) -> None:
        values = self.detect(tmp_path, [path])
        assert values[SERVICES_KEY] == compact([self.BILLING])
        assert values[IMAGES_KEY] == compact([{"folder": self.BILLING, "name": "billing"}])
        assert values[PACKAGES_KEY] == "[]"

    def test_the_openapi_document_of_a_new_layout_service_selects_every_front_end(self, tmp_path: Path) -> None:
        values = self.detect(tmp_path, [f"{self.BILLING}/openapi.json"])
        assert values[SERVICES_KEY] == compact([self.BILLING])
        assert values[TYPESCRIPT_KEY] == compact(sorted(ALL_TYPESCRIPT))

    def test_the_bruno_collection_of_a_new_layout_service_selects_it(self, tmp_path: Path) -> None:
        values = self.detect(tmp_path, ["bruno/billing/tests/health.bru"])
        assert values[SERVICES_KEY] == compact([self.BILLING])
        assert values[REPOSITORY_KEY] == "true"
        assert values[IMAGES_KEY] == "[]"

    def test_the_readme_of_backend_selects_nothing(self, tmp_path: Path) -> None:
        values = self.detect(tmp_path, ["backend/README.md"])
        assert values[SERVICES_KEY] == "[]"
        assert values[IMAGES_KEY] == "[]"
