from __future__ import annotations

import re
from pathlib import Path
from typing import List

import pytest

ROOT = Path(__file__).resolve().parents[3]
BASE_URL_NAME = "ERP_E2E_BASE_URL"
BASE_URL_USE = re.compile(r"baseURL:\s*process\.env\.ERP_E2E_BASE_URL\b")
ANY_BASE_URL_NAME = re.compile(r"ERP_E2E_\w*BASE_URL\w*")


class TestPlaywrightBaseUrl:
    def configs(self, root: Path) -> List[Path]:
        found = (root / "frontend").rglob("playwright.config.ts")
        return sorted(path for path in found if "node_modules" not in path.parts)

    def problem(self, config: Path) -> str:
        text = config.read_text(encoding="utf-8")
        names = set(ANY_BASE_URL_NAME.findall(text))
        if names - {BASE_URL_NAME}:
            return f"{config} reads {sorted(names - {BASE_URL_NAME})}"
        if not BASE_URL_USE.search(text):
            return f"{config} does not set baseURL from process.env.{BASE_URL_NAME}"
        return ""

    def test_every_playwright_config_reads_the_base_url_the_runs_give(self) -> None:
        configs = self.configs(ROOT)
        assert configs
        assert [problem for problem in map(self.problem, configs) if problem] == []

    @pytest.mark.parametrize("name", ["ERP_E2E_DEVOPS_BASE_URL", "ERP_E2E_BASE_URL_DEVOPS", "ERP_E2E_APP_BASE_URL"])
    def test_a_config_reading_another_base_url_variable_is_refused(self, tmp_path: Path, name: str) -> None:
        config = tmp_path / "frontend" / "app" / "e2e" / "playwright.config.ts"
        config.parent.mkdir(parents=True)
        config.write_text(f"use: {{ baseURL: process.env.{name} ?? 'http://localhost' }}\n", encoding="utf-8")
        assert self.problem(self.configs(tmp_path)[0]) != ""

    def test_a_config_without_a_base_url_is_refused(self, tmp_path: Path) -> None:
        config = tmp_path / "frontend" / "app" / "e2e" / "playwright.config.ts"
        config.parent.mkdir(parents=True)
        config.write_text("export default {}\n", encoding="utf-8")
        assert self.problem(config) != ""

    def test_node_modules_are_not_read(self, tmp_path: Path) -> None:
        config = tmp_path / "frontend" / "app" / "node_modules" / "x" / "playwright.config.ts"
        config.parent.mkdir(parents=True)
        config.write_text("", encoding="utf-8")
        assert self.configs(tmp_path) == []
