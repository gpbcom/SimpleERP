from __future__ import annotations

from pathlib import Path
from typing import Dict, List

from erp_ci.changes.change_discovery import ChangeDiscovery
from tests.infra.compose.images.helpers import E2E, ROOT, services


class TestImageNames:
    def names(self, root: Path) -> Dict[str, str]:
        discovery = ChangeDiscovery(root)
        return {folder: discovery.image_name(folder) for folder in discovery.images()}

    def duplicates(self, names: Dict[str, str]) -> List[str]:
        values = list(names.values())
        return sorted({name for name in values if values.count(name) > 1})

    def compose_images(self) -> Dict[str, str]:
        found: Dict[str, str] = {}
        for service in services(E2E).values():
            build = service.get("build")
            image = service.get("image")
            if isinstance(build, dict) and isinstance(image, str):
                folder = str(build["dockerfile"]).rsplit("/", 1)[0]
                found[folder] = image.split("}-", 1)[1].split(":", 1)[0]
        return found

    def test_no_two_folders_with_a_dockerfile_share_an_image_name(self) -> None:
        assert self.names(ROOT)
        assert self.duplicates(self.names(ROOT)) == []

    def test_the_image_names_of_compose_e2e_are_those_ci_gives_the_folders(self) -> None:
        names = self.names(ROOT)
        compose = self.compose_images()
        assert compose
        assert {folder: names.get(folder) for folder in compose} == compose

    def test_a_folder_taking_the_name_of_another_is_refused(self, tmp_path: Path) -> None:
        for folder in ("backend/services/devops", "backend/services/platform", "frontend/platform"):
            (tmp_path / folder).mkdir(parents=True)
            (tmp_path / folder / "Dockerfile").write_text("FROM scratch\n", encoding="utf-8")
        (tmp_path / "frontend/platform/package.json").write_text("{}\n", encoding="utf-8")
        assert self.duplicates(self.names(tmp_path)) == ["platform"]
