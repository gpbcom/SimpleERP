"""The tag rules pass a clean tree and catch each breach (D586, rule 1)."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, List

import pytest

from tests.conventions.tags.tag_scanner import TagScanner


class TestTagScanner:
    APP: ClassVar[str] = "backend/demo/src/erp_demo/api/app.py"
    ROUTER: ClassVar[str] = "backend/demo/src/erp_demo/api/v1/items.py"
    RULES: ClassVar[List[str]] = [
        "tags_not_in_kebab_case",
        "endpoints_without_one_tag",
        "tags_missing_from_app_tags",
    ]

    def app(self, *names: str) -> str:
        entries = ", ".join(f'{{"name": "{name}", "description": "d"}}' for name in names)
        return (
            "from __future__ import annotations\n\nfrom typing import ClassVar, Dict, List\n\n\n"
            f"class AppFactory:\n    TAGS: ClassVar[List[Dict[str, str]]] = [{entries}]\n"
        )

    def router(self, router_tags: str = '["items"]', decorator_tags: str = "") -> str:
        router = f"APIRouter(tags={router_tags})" if router_tags else "APIRouter()"
        extra = f", tags={decorator_tags}" if decorator_tags else ""
        return (
            "from __future__ import annotations\n\nfrom fastapi import APIRouter\n\n"
            f"router = {router}\n\n\n"
            f'@router.get("/items"{extra})\nasync def read() -> str:\n    return "x"\n'
        )

    def write(self, root: Path, files: Dict[str, str]) -> Path:
        base = {
            "pyproject.toml": "[tool.ruff]\n",
            "backend/demo/Dockerfile": "FROM scratch\n",
            self.APP: self.app("items"),
            self.ROUTER: self.router(),
        }
        for name, text in {**base, **files}.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")
        return root

    def offenders(self, root: Path, rule: str) -> List[str]:
        return getattr(TagScanner(root), rule)()

    def test_a_clean_tree_passes_every_rule(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {})
        assert [found for rule in self.RULES for found in self.offenders(root, rule)] == []

    def test_decorators_with_one_tag_each_and_a_router_with_none_pass(self, tmp_path: Path) -> None:
        text = (
            "from __future__ import annotations\n\nfrom fastapi import APIRouter\n\nrouter = APIRouter()\n\n\n"
            '@router.get("/a", tags=["runs"])\nasync def read_a() -> str:\n    return "a"\n\n\n'
            '@router.get("/b", tags=["rights"])\nasync def read_b() -> str:\n    return "b"\n'
        )
        root = self.write(tmp_path, {self.ROUTER: text, self.APP: self.app("runs", "rights")})
        assert [found for rule in self.RULES for found in self.offenders(root, rule)] == []

    @pytest.mark.parametrize("tag", ["Agent runs", "agent_runs", "Health"])
    def test_a_tag_not_in_kebab_case_on_a_router_is_reported(self, tmp_path: Path, tag: str) -> None:
        root = self.write(tmp_path, {self.ROUTER: self.router(f'["{tag}"]'), self.APP: self.app(tag)})
        found = self.offenders(root, "tags_not_in_kebab_case")
        assert len(found) == 2
        assert any(line.startswith(f"{self.ROUTER}:") and line.endswith(f"'{tag}'") for line in found)

    @pytest.mark.parametrize("tag", ["Agent runs", "agent_runs"])
    def test_a_tag_not_in_kebab_case_on_a_decorator_is_reported(self, tmp_path: Path, tag: str) -> None:
        root = self.write(tmp_path, {self.ROUTER: self.router("", f'["{tag}"]'), self.APP: self.app("items")})
        found = self.offenders(root, "tags_not_in_kebab_case")
        assert len(found) == 1
        assert found[0].startswith(f"{self.ROUTER}:")

    @pytest.mark.parametrize("tag", ["Agent runs", "agent_runs"])
    def test_a_tag_not_in_kebab_case_in_app_tags_is_reported(self, tmp_path: Path, tag: str) -> None:
        root = self.write(tmp_path, {self.APP: self.app("items", tag)})
        found = self.offenders(root, "tags_not_in_kebab_case")
        assert len(found) == 1
        assert found[0].startswith(f"{self.APP}:")
        assert found[0].endswith(f"'{tag}'")

    def test_an_endpoint_without_a_tag_is_reported(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {self.ROUTER: self.router("")})
        found = self.offenders(root, "endpoints_without_one_tag")
        assert len(found) == 1
        assert found[0].startswith(f"{self.ROUTER}:")
        assert found[0].endswith("read has 0 tags")

    def test_an_endpoint_with_a_router_tag_and_a_decorator_tag_is_reported(self, tmp_path: Path) -> None:
        files = {self.ROUTER: self.router('["items"]', '["more"]'), self.APP: self.app("items", "more")}
        root = self.write(tmp_path, files)
        found = self.offenders(root, "endpoints_without_one_tag")
        assert len(found) == 1
        assert found[0].endswith("read has 2 tags")

    def test_an_endpoint_tag_missing_from_app_tags_is_reported(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {self.APP: self.app("other")})
        found = self.offenders(root, "tags_missing_from_app_tags")
        assert len(found) == 1
        assert found[0].startswith(f"{self.ROUTER}:")
        assert found[0].endswith("'items'")

    def test_a_function_without_a_route_decorator_is_no_endpoint(self, tmp_path: Path) -> None:
        provider = "from __future__ import annotations\n\n\ndef get_item() -> str:\n    return 'x'\n"
        root = self.write(tmp_path, {"backend/demo/src/erp_demo/api/dependencies.py": provider})
        assert self.offenders(root, "endpoints_without_one_tag") == []

    def test_offenders_are_sorted(self, tmp_path: Path) -> None:
        other = "backend/demo/src/erp_demo/api/v1/another.py"
        root = self.write(tmp_path, {self.ROUTER: self.router(""), other: self.router("")})
        found = self.offenders(root, "endpoints_without_one_tag")
        assert len(found) == 2
        assert found == sorted(found)
