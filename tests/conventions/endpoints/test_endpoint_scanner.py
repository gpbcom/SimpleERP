"""The endpoint rules pass a clean tree and catch each breach (D576, 'Endpoints and docstrings')."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, List

import pytest

from tests.conventions.endpoints.endpoint_scanner import EndpointScanner


class TestEndpointScanner:
    ROUTER: ClassVar[str] = "backend/demo/src/erp_demo/api/v1/items.py"
    PROVIDERS: ClassVar[str] = "backend/demo/src/erp_demo/api/dependencies.py"
    SERVICE_FILE: ClassVar[str] = "backend/demo/src/erp_demo/service/item_service.py"
    HARNESS_FILE: ClassVar[str] = ".claude/scripts/erp_harness/demo/demo_reader.py"
    API_HELPER: ClassVar[str] = "backend/demo/src/erp_demo/api/v1/helpers.py"
    TEST_FILE: ClassVar[str] = "backend/demo/tests/test_items.py"
    RULES: ClassVar[List[str]] = [
        "sync_endpoints",
        "endpoint_docstrings_without_form_feed",
        "form_feeds_outside_endpoints",
    ]
    HEAD: ClassVar[str] = (
        "from __future__ import annotations\n\nfrom fastapi import APIRouter\n\nrouter = APIRouter()\n\n"
    )
    CLEAN_DOC: ClassVar[str] = '    """Read an item.\n\n    \\f\n    Returns:\n        The item.\n    """\n'

    def write(self, root: Path, files: Dict[str, str]) -> Path:
        base = {
            "pyproject.toml": "[tool.ruff]\n",
            "backend/demo/Dockerfile": "FROM scratch\n",
            "backend/demo/pyproject.toml": '[project]\nname = "erp-demo"\n',
            self.ROUTER: self.route("async", self.CLEAN_DOC),
        }
        for name, text in {**base, **files}.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")
        return root

    def route(self, keyword: str, doc: str, method: str = "get") -> str:
        prefix = f"{keyword} " if keyword else ""
        return self.HEAD + f'@router.{method}("/items")\n{prefix}def read() -> str:\n' + doc + "    return 'x'\n"

    def offenders(self, root: Path, rule: str) -> List[str]:
        return getattr(EndpointScanner(root), rule)()

    def test_a_clean_tree_passes_every_rule(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {})
        assert [found for rule in self.RULES for found in self.offenders(root, rule)] == []

    @pytest.mark.parametrize("method", ["get", "post", "put", "patch", "delete", "head", "options"])
    def test_a_sync_endpoint_is_reported(self, tmp_path: Path, method: str) -> None:
        root = self.write(tmp_path, {self.ROUTER: self.route("", self.CLEAN_DOC, method)})
        found = self.offenders(root, "sync_endpoints")
        assert len(found) == 1
        assert found[0].startswith(f"{self.ROUTER}:")

    def test_an_async_endpoint_is_not_reported_as_sync(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {self.ROUTER: self.route("async", self.CLEAN_DOC, "post")})
        assert self.offenders(root, "sync_endpoints") == []

    def test_a_provider_without_a_route_decorator_is_no_endpoint(self, tmp_path: Path) -> None:
        provider = "from __future__ import annotations\n\n\ndef get_item() -> str:\n    return 'x'\n"
        root = self.write(tmp_path, {self.PROVIDERS: provider})
        assert self.offenders(root, "sync_endpoints") == []
        assert self.offenders(root, "endpoint_docstrings_without_form_feed") == []

    def test_a_sync_route_function_outside_an_api_folder_is_no_endpoint(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {self.SERVICE_FILE: self.route("", self.CLEAN_DOC)})
        assert self.offenders(root, "sync_endpoints") == []

    def test_sync_endpoints_are_sorted(self, tmp_path: Path) -> None:
        other = "backend/demo/src/erp_demo/api/v1/another.py"
        text = self.route("", self.CLEAN_DOC)
        root = self.write(tmp_path, {self.ROUTER: text, other: text})
        found = self.offenders(root, "sync_endpoints")
        assert len(found) == 2
        assert found == sorted(found)

    @pytest.mark.parametrize(
        "doc",
        [
            "",
            '    """Read an item."""\n',
            '    """Read an item.\n\n    Returns:\n        The item.\n    """\n',
            '    """\n    \\f\n    Returns:\n        The item.\n    """\n',
            '    """Read an item.\n\n    \\f\n    More prose after the form feed.\n    """\n',
            '    """Read an item.\n\n    \\f\n    Returns:\n        The item.\n    Free text.\n    """\n',
        ],
        ids=["no-docstring", "no-form-feed", "no-form-feed-with-sections", "no-description", "prose", "late-prose"],
    )
    def test_an_endpoint_docstring_breaching_the_shape_is_reported(self, tmp_path: Path, doc: str) -> None:
        root = self.write(tmp_path, {self.ROUTER: self.route("async", doc)})
        found = self.offenders(root, "endpoint_docstrings_without_form_feed")
        assert len(found) == 1
        assert found[0].startswith(f"{self.ROUTER}:")

    @pytest.mark.parametrize(
        "doc",
        [
            '    """Read an item.\n\n    \\f\n    Returns:\n        The item.\n    """\n',
            '    """Read an item.\n\n    \\f\n    Args:\n        item (str): The item.\n\n'
            '    Raises:\n        SEItem: When it is missing.\n    """\n',
            '    """Read an item.\n\n    \\f\n    """\n',
        ],
        ids=["returns", "args-and-raises", "no-sections"],
    )
    def test_an_endpoint_docstring_with_description_form_feed_and_sections_passes(
        self, tmp_path: Path, doc: str
    ) -> None:
        root = self.write(tmp_path, {self.ROUTER: self.route("async", doc)})
        assert self.offenders(root, "endpoint_docstrings_without_form_feed") == []

    @pytest.mark.parametrize("path", [SERVICE_FILE, HARNESS_FILE, API_HELPER], ids=["service", "harness", "api-helper"])
    @pytest.mark.parametrize(
        "text",
        [
            'class Item:\n    """An item.\n\n    \\f\n    Attributes:\n        name (str): Name.\n    """\n',
            'def build() -> None:\n    """Build.\n\n    \\f\n    """\n',
            'class Item:\n    def build(self) -> None:\n        """Build.\n\n        \\f\n        """\n',
            '"""A module.\n\n\\f\n"""\n',
        ],
        ids=["class", "function", "method", "module"],
    )
    def test_a_form_feed_outside_an_endpoint_is_reported(self, tmp_path: Path, path: str, text: str) -> None:
        root = self.write(tmp_path, {path: text})
        found = self.offenders(root, "form_feeds_outside_endpoints")
        assert len(found) == 1
        assert found[0].startswith(f"{path}:")

    def test_a_form_feed_in_a_test_file_is_not_reported(self, tmp_path: Path) -> None:
        text = 'def test_it() -> None:\n    """Check.\n\n    \\f\n    """\n'
        root = self.write(tmp_path, {self.TEST_FILE: text})
        assert self.offenders(root, "form_feeds_outside_endpoints") == []

    def test_the_form_feed_of_an_endpoint_is_not_reported_outside_endpoints(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {})
        assert self.offenders(root, "form_feeds_outside_endpoints") == []

    def test_a_docstring_without_a_form_feed_outside_an_endpoint_is_not_reported(self, tmp_path: Path) -> None:
        root = self.write(tmp_path, {self.SERVICE_FILE: 'class Item:\n    """An item."""\n'})
        assert self.offenders(root, "form_feeds_outside_endpoints") == []
