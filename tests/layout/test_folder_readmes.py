from __future__ import annotations

import re
from pathlib import Path
from typing import ClassVar, List

import pytest


class TestFolderReadmes:
    ROOT: ClassVar[Path] = Path(__file__).resolve().parents[2]
    # A title is a Markdown heading, or the centred ``<h1>`` of the root README's header (TKT-29), which sits inside a
    # ``<p align="center">`` wrapper.
    TITLE: ClassVar[re.Pattern[str]] = re.compile(r"^(?:# (?P<markdown>.*)|<h1[^>]*>(?P<html>.*?)</h1>)$")
    WRAPPER: ClassVar[re.Pattern[str]] = re.compile(r"^</?p\b[^>]*>$")
    D438: ClassVar[Path] = ROOT / "docs" / "specs" / "06-decisions" / "technical" / "d438-repository-layout.md"
    # ``backend/services`` holds the services of D438 until T1.37 moves them to ``backend/`` (D576): its README is
    # required while the folder exists.
    OLD_SERVICES: ClassVar[List[str]] = ["backend/services"] if (ROOT / "backend" / "services").is_dir() else []
    FOLDERS: ClassVar[List[str]] = [
        "backend",
        "backend/models",
        "backend/shared",
        *OLD_SERVICES,
        "frontend",
        "frontend/backoffice",
        "frontend/mobile",
        "frontend/packages",
        "plugins",
        "sdk",
        "infra",
        "infra/compose",
        "infra/helm",
        "infra/terraform",
        "packs",
        "packs/countries",
        "packs/sectors",
    ]

    def readme_lines(self, folder: str) -> List[str]:
        path = self.ROOT / folder / "README.md"
        assert path.is_file(), f"{folder}/README.md is missing."
        return [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]

    @pytest.mark.parametrize("folder", FOLDERS, ids=lambda folder: folder)
    def test_the_folder_has_a_readme(self, folder: str) -> None:
        assert (self.ROOT / folder / "README.md").is_file()

    @pytest.mark.parametrize("folder", FOLDERS, ids=lambda folder: folder)
    def test_the_readme_starts_with_a_title(self, folder: str) -> None:
        lines = [line for line in self.readme_lines(folder) if not self.WRAPPER.match(line)]
        assert lines
        title = self.TITLE.match(lines[0])
        assert title
        assert (title.group("markdown") or title.group("html") or "").strip()

    @pytest.mark.parametrize("folder", FOLDERS, ids=lambda folder: folder)
    def test_the_readme_says_what_the_folder_holds(self, folder: str) -> None:
        lines = self.readme_lines(folder)
        assert len(lines) > 1
        assert any(not line.startswith("#") for line in lines[1:])

    @pytest.mark.parametrize("folder", FOLDERS, ids=lambda folder: folder)
    def test_the_readme_links_d438(self, folder: str) -> None:
        text = "\n".join(self.readme_lines(folder))
        targets = [part.split(")", 1)[0] for part in text.split("](")[1:]]
        resolved = [
            (self.ROOT / folder / target.split("#", 1)[0]).resolve()
            for target in targets
            if target.split("#", 1)[0].endswith("d438-repository-layout.md")
        ]
        assert self.D438.resolve() in resolved
