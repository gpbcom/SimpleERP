"""The detector reads one layout: a service is a ``backend/<name>/`` folder (D576).

A ``backend/<name>/`` folder is a service when it holds a ``Dockerfile`` and a ``pyproject.toml``, and
``backend/models`` and ``backend/shared`` never are. ``backend/services/<name>/`` of the layout D438 moved to
``backend/<name>/`` and is no longer read.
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
from tests.ci.bruno_collection.helpers import OPENAPI, SERVICE_NAME, run_script, spec
from tests.ci.detect_changes.helpers import (
    ALL_TYPESCRIPT,
    IMAGES_KEY,
    PACKAGES_KEY,
    REPOSITORY_KEY,
    SALES,
    SERVICES_KEY,
    STOCK,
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

    def test_every_service_is_listed_as_a_service_and_an_image(self, tmp_path: Path) -> None:
        values = self.detect(tmp_path, [], "--all")
        services = json.loads(values[SERVICES_KEY])
        assert services == sorted([self.BILLING, SALES, STOCK])
        folders = [image["folder"] for image in json.loads(values[IMAGES_KEY])]
        assert self.BILLING in folders
        assert SALES in folders

    def test_a_folder_of_backend_without_a_dockerfile_or_a_library_is_no_service(self, tmp_path: Path) -> None:
        discovery = ChangeDiscovery(self.tree(tmp_path))
        assert "backend/drafts" not in discovery.services()
        assert "backend/shared" not in discovery.services()
        assert "backend/_template" not in discovery.images()

    @pytest.mark.parametrize("path", ["backend/billing/src/erp_billing/api/app.py", "backend/billing/Dockerfile"])
    def test_a_change_in_a_service_selects_it_and_its_image(self, tmp_path: Path, path: str) -> None:
        values = self.detect(tmp_path, [path])
        assert values[SERVICES_KEY] == compact([self.BILLING])
        assert values[IMAGES_KEY] == compact([{"folder": self.BILLING, "name": "billing"}])
        assert values[PACKAGES_KEY] == "[]"

    def test_the_openapi_document_of_a_service_selects_every_front_end(self, tmp_path: Path) -> None:
        values = self.detect(tmp_path, [f"{self.BILLING}/openapi.json"])
        assert values[SERVICES_KEY] == compact([self.BILLING])
        assert values[TYPESCRIPT_KEY] == compact(sorted(ALL_TYPESCRIPT))

    def test_the_bruno_collection_of_a_service_selects_it(self, tmp_path: Path) -> None:
        values = self.detect(tmp_path, ["bruno/billing/tests/health.bru"])
        assert values[SERVICES_KEY] == compact([self.BILLING])
        assert values[REPOSITORY_KEY] == "true"
        assert values[IMAGES_KEY] == "[]"

    def test_the_readme_of_backend_selects_nothing(self, tmp_path: Path) -> None:
        values = self.detect(tmp_path, ["backend/README.md"])
        assert values[SERVICES_KEY] == "[]"
        assert values[IMAGES_KEY] == "[]"

    @pytest.mark.parametrize(
        "path",
        [
            "backend/services/x/src/erp_x/app.py",
            "backend/services/x/pyproject.toml",
            "backend/services/x/Dockerfile",
            "backend/services/x/openapi.json",
        ],
    )
    def test_a_change_under_the_old_services_folder_selects_no_service(self, tmp_path: Path, path: str) -> None:
        files = {
            "backend/services/x/pyproject.toml": "[project]\nname = 'x'\n",
            "backend/services/x/Dockerfile": "FROM scratch\n",
        }
        write_repo(tmp_path)
        for relative, content in files.items():
            (tmp_path / relative).parent.mkdir(parents=True, exist_ok=True)
            (tmp_path / relative).write_text(content, encoding="utf-8")
        result = run_detector(tmp_path, [path])
        assert result.returncode == 0, result.stderr
        values = outputs(result)
        assert "backend/services/x" not in json.loads(values[SERVICES_KEY])
        assert values[SERVICES_KEY] == "[]"
        assert values[IMAGES_KEY] == "[]"

    def test_the_old_services_folder_lists_no_service(self, tmp_path: Path) -> None:
        discovery = ChangeDiscovery(self.tree(tmp_path))
        (tmp_path / "backend/services/x").mkdir(parents=True)
        (tmp_path / "backend/services/x/pyproject.toml").write_text("[project]\nname = 'x'\n", encoding="utf-8")
        (tmp_path / "backend/services/x/Dockerfile").write_text("FROM scratch\n", encoding="utf-8")
        assert "backend/services/x" not in discovery.services()
        assert "backend/services/x" not in discovery.images()
        assert "backend/services" not in discovery.services()

    def test_the_bruno_collection_command_ignores_a_service_folder_of_the_old_layout(self, tmp_path: Path) -> None:
        folder = tmp_path / "backend" / "services" / SERVICE_NAME
        folder.mkdir(parents=True)
        (folder / OPENAPI).write_text(json.dumps(spec()), encoding="utf-8")
        old = run_script(tmp_path, "generate", "--service", f"backend/services/{SERVICE_NAME}", "--root", str(tmp_path))
        assert old.returncode != 0
        assert not (tmp_path / "bruno" / SERVICE_NAME).exists()
