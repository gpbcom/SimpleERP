from __future__ import annotations

# Standard library imports
import re
import tomllib
from pathlib import Path
from typing import ClassVar, Dict, List, Set, Tuple

# Third-party imports
import pytest

# First-party imports
from erp_harness.models.json_types import JsonTypes


class TestDatabasePackages:
    ROOT: ClassVar[Path] = Path(__file__).resolve().parents[3]
    REQUIREMENT: ClassVar[re.Pattern[str]] = re.compile(r"^\s*([A-Za-z0-9_.\-]+)\s*(?:\[([^\]]*)\])?")
    EXPECTED: ClassVar[Dict[str, Tuple[str, List[str]]]] = {
        "devops": ("backend/devops", ["sqlalchemy[asyncio]", "psycopg[binary]", "alembic"]),
        "erp-outbox": ("backend/shared/outbox", ["sqlalchemy", "psycopg[binary]", "alembic"]),
        "erp-metering": ("backend/shared/metering", ["sqlalchemy", "erp-logging"]),
        "erp-logging": ("backend/shared/logging", ["fastapi"]),
    }
    LOCK_PACKAGES: ClassVar[List[str]] = ["sqlalchemy", "psycopg", "alembic"]

    def read_toml(self, path: Path) -> Dict[str, JsonTypes.Object]:
        with path.open("rb") as handle:
            return tomllib.load(handle)

    def parse(self, requirement: str) -> Tuple[str, Set[str]]:
        match = self.REQUIREMENT.match(requirement)
        assert match is not None, requirement
        name = re.sub(r"[-_.]+", "-", match.group(1)).lower()
        extras = {part.strip().lower() for part in (match.group(2) or "").split(",") if part.strip()}
        return name, extras

    def lock_entry(self, project: str) -> Dict[str, JsonTypes.Object]:
        lock = self.read_toml(self.ROOT / "uv.lock")
        entries = [entry for entry in lock["package"] if entry["name"] == project]
        assert len(entries) == 1, project
        return entries[0]

    @pytest.mark.parametrize(
        ("project", "requirement"),
        [(project, requirement) for project, (_, items) in EXPECTED.items() for requirement in items],
    )
    def test_the_manifest_of_a_project_requires_its_package(self, project: str, requirement: str) -> None:
        folder, _ = self.EXPECTED[project]
        manifest = self.read_toml(self.ROOT / folder / "pyproject.toml")
        declared = [self.parse(item) for item in manifest["project"]["dependencies"]]
        name, extras = self.parse(requirement)
        assert any(found == name and extras <= found_extras for found, found_extras in declared)

    @pytest.mark.parametrize("package", LOCK_PACKAGES)
    def test_the_lock_holds_the_package(self, package: str) -> None:
        lock = self.read_toml(self.ROOT / "uv.lock")
        assert package in {entry["name"] for entry in lock["package"]}

    @pytest.mark.parametrize(
        ("project", "requirement"),
        [(project, requirement) for project, (_, items) in EXPECTED.items() for requirement in items],
    )
    def test_the_lock_entry_of_a_project_lists_its_package(self, project: str, requirement: str) -> None:
        name, extras = self.parse(requirement)
        listed = self.lock_entry(project)["dependencies"]
        assert any(item["name"] == name and extras <= set(item.get("extra", [])) for item in listed)

    def test_devops_depends_on_no_workspace_project_but_the_models(self) -> None:
        lock = self.read_toml(self.ROOT / "uv.lock")
        workspace = {
            entry["name"] for entry in lock["package"] if "editable" in entry["source"] or "virtual" in entry["source"]
        }
        used = {item["name"] for item in self.lock_entry("devops")["dependencies"]}
        assert used & workspace == {"erp-models", "common-storage-lib"}
