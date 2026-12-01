"""Dependabot's docker entry covers the base image of every image folder, and no update outgrows the project."""

from __future__ import annotations

# Standard library imports
import json
import re
from fnmatch import fnmatch
from pathlib import Path
from typing import ClassVar, Dict, List, Set, Union

# Third-party imports
import pytest
import yaml

# First-party imports
from erp_ci.changes.change_discovery import ChangeDiscovery


class TestDependabot:
    ROOT: ClassVar[Path] = Path(__file__).resolve().parents[3]
    LAYOUTS: ClassVar[Dict[str, Dict[str, str]]] = {
        "D576": {"backend/sales/Dockerfile": "FROM scratch\n", "backend/sales/pyproject.toml": ""},
        "portal": {
            "frontend/portals/customer/Dockerfile": "FROM scratch\n",
            "frontend/portals/customer/package.json": "",
        },
        "front-end": {"frontend/backoffice/Dockerfile": "FROM scratch\n", "frontend/backoffice/package.json": ""},
    }
    MAJOR: ClassVar[str] = "version-update:semver-major"
    MINOR: ClassVar[str] = "version-update:semver-minor"

    def updates(self, ecosystem: str) -> Dict[str, Union[str, List[str], List[Dict[str, Union[str, List[str]]]]]]:
        config = yaml.safe_load((self.ROOT / ".github" / "dependabot.yml").read_text(encoding="utf-8"))
        entries = [entry for entry in config["updates"] if entry["package-ecosystem"] == ecosystem]
        assert len(entries) == 1
        return entries[0]

    def ignored(self, ecosystem: str, dependency: str) -> Set[str]:
        rules = self.updates(ecosystem).get("ignore", [])
        assert isinstance(rules, list)
        return {
            str(kind)
            for rule in rules
            if isinstance(rule, dict) and rule["dependency-name"] == dependency
            for kind in rule["update-types"]
        }

    def docker_directories(self) -> List[str]:
        return [str(directory) for directory in self.updates("docker")["directories"]]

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

    def test_the_python_base_image_takes_only_patch_updates_of_its_minor(self) -> None:
        assert self.ignored("docker", "python") == {self.MAJOR, self.MINOR}

    @pytest.mark.parametrize("dependency", ["typescript", "@types/node"])
    def test_typescript_and_the_node_types_take_no_major_update(self, dependency: str) -> None:
        assert self.ignored("npm", dependency) == {self.MAJOR}

    def test_the_node_base_image_takes_no_major_update(self) -> None:
        assert self.ignored("docker", "node") == {self.MAJOR}

    def test_every_node_base_image_runs_the_node_major_of_the_engines(self) -> None:
        engines = json.loads((self.ROOT / "package.json").read_text(encoding="utf-8"))["engines"]["node"]
        major = re.sub(r"\D", "", engines)
        images = {
            str(path.relative_to(self.ROOT)): found
            for path in self.ROOT.glob("frontend/**/Dockerfile")
            if "node_modules" not in path.parts
            for found in re.findall(r"^FROM node:(\d+)", path.read_text(encoding="utf-8"), flags=re.MULTILINE)
        }
        assert images
        assert {path: found for path, found in images.items() if found != major} == {}
