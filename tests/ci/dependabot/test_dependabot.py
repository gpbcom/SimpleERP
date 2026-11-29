"""Dependabot's docker entry covers the base image of every image folder, in either layout of the services (D576)."""

from __future__ import annotations

# Standard library imports
from fnmatch import fnmatch
from pathlib import Path
from typing import ClassVar, Dict, List

# Third-party imports
import pytest
import yaml

# First-party imports
from erp_ci.changes.change_discovery import ChangeDiscovery


class TestDependabot:
    ROOT: ClassVar[Path] = Path(__file__).resolve().parents[3]
    LAYOUTS: ClassVar[Dict[str, Dict[str, str]]] = {
        "D438": {"backend/services/sales/Dockerfile": "FROM scratch\n", "backend/services/sales/pyproject.toml": ""},
        "D576": {"backend/sales/Dockerfile": "FROM scratch\n", "backend/sales/pyproject.toml": ""},
        "portal": {
            "frontend/portals/customer/Dockerfile": "FROM scratch\n",
            "frontend/portals/customer/package.json": "",
        },
        "front-end": {"frontend/backoffice/Dockerfile": "FROM scratch\n", "frontend/backoffice/package.json": ""},
    }

    def docker_directories(self) -> List[str]:
        config = yaml.safe_load((self.ROOT / ".github" / "dependabot.yml").read_text(encoding="utf-8"))
        entries = [entry for entry in config["updates"] if entry["package-ecosystem"] == "docker"]
        assert len(entries) == 1
        return [str(directory) for directory in entries[0]["directories"]]

    def covered(self, folder: str) -> bool:
        return any(fnmatch(f"/{folder}", pattern) for pattern in self.docker_directories())

    def test_every_image_folder_of_the_repository_is_covered(self) -> None:
        folders = ChangeDiscovery(self.ROOT).images()
        assert folders
        assert [folder for folder in folders if not self.covered(folder)] == []

    @pytest.mark.parametrize("layout", sorted(LAYOUTS))
    def test_an_image_folder_of_each_layout_is_covered(self, tmp_path: Path, layout: str) -> None:
        for relative, content in self.LAYOUTS[layout].items():
            path = tmp_path / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        folders = ChangeDiscovery(tmp_path).images()
        assert len(folders) == 1
        assert self.covered(folders[0])
