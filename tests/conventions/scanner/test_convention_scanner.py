"""The convention rules pass on an empty tree and catch each violation in the layout of decision D576."""

from __future__ import annotations

from pathlib import Path
from typing import Dict

import pytest

from tests.conventions.convention_scanner import ConventionScanner

SERVICE = "backend/sales/src/erp_sales"
CLEAN_SERVICE: Dict[str, str] = {
    "backend/sales/Dockerfile": "FROM scratch\n",
    "backend/stock/Dockerfile": "FROM scratch\n",
    f"{SERVICE}/api/__init__.py": "",
    f"{SERVICE}/service/__init__.py": "",
    f"{SERVICE}/storage/__init__.py": "",
}


HELPERS = "    ############################\n    # Internal Helpers Methods #\n    ############################\n\n"
PUBLIC = "    ############################\n    # Publicly Exposed Methods #\n    ############################\n\n"
SYNC_HELPER = "    def _a(self) -> None: ...\n\n"
ASYNC_HELPER = "    async def _b(self) -> None: ...\n\n"
SYNC_PUBLIC = "    def c(self) -> None: ...\n\n"
ASYNC_PUBLIC = "    async def d(self) -> None: ...\n\n"
ROUTER_MODULE = (
    "from fastapi import APIRouter\n\n"
    'router = APIRouter(prefix="/v1/quotes", tags=["Quotes"])\n\n\n'
    '@router.get("")\nasync def list_quotes() -> None: ...\n\n\n'
    '@router.post("", status_code=201)\ndef add_quote() -> None: ...\n'
)


def write(root: Path, files: Dict[str, str]) -> ConventionScanner:
    for name, text in {**CLEAN_SERVICE, **files}.items():
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text(text, encoding="utf-8")
    return ConventionScanner(root)


class TestConventionScanner:
    RULES = (
        "nested_functions",
        "staticmethods",
        "files_with_several_classes",
        "crowded_folders",
        "any_imports",
        "underscore_instance_attributes",
        "underscore_class_attributes",
        "layer_imports",
        "foreign_service_imports",
        "top_level_layer_packages",
        "services_missing_layers",
        "lifecycle_offenders",
        "node_offenders",
        "models_outside_models",
        "models_outside_the_library",
        "models_packages_outside_the_library",
        "async_before_sync",
        "npm_scope_offenders",
        "module_level_code",
    )

    @pytest.mark.parametrize("rule", RULES)
    def test_an_empty_tree_passes_every_rule(self, tmp_path: Path, rule: str) -> None:
        assert getattr(ConventionScanner(tmp_path), rule)() == []

    @pytest.mark.parametrize("rule", RULES)
    def test_a_clean_service_passes_every_rule(self, tmp_path: Path, rule: str) -> None:
        assert getattr(write(tmp_path, {}), rule)() == []

    @pytest.mark.parametrize(
        ("rule", "name", "text"),
        [
            ("nested_functions", "tests/test_a.py", "def a() -> None:\n    def b() -> None: ...\n"),
            ("nested_functions", f"{SERVICE}/service/a.py", "def a() -> None:\n    def b() -> None: ...\n"),
            ("staticmethods", "plugins/shop/src/erp_shop/a.py", "class A:\n    @staticmethod\n    def b(): ...\n"),
            ("files_with_several_classes", "backend/sales/tests/test_a.py", "class A: ...\nclass B: ...\n"),
            ("any_imports", "sdk/src/erp_sdk/a.py", "from typing import Any\n"),
            (
                "underscore_instance_attributes",
                "backend/models/tests/test_a.py",
                "class A:\n    def f(self):\n        self._x = 1\n",
            ),
            ("underscore_class_attributes", "backend/shared/log/src/erp_log/a.py", "class A:\n    _X = 1\n"),
            ("layer_imports", f"{SERVICE}/storage/a.py", "from erp_sales.service.quotes import QuoteService\n"),
            ("layer_imports", f"{SERVICE}/models/a.py", "import erp_sales.storage.quotes\n"),
            ("layer_imports", f"{SERVICE}/api/a.py", "from erp_sales.storage import x\n"),
            (
                "foreign_service_imports",
                "backend/stock/src/erp_stock/service/a.py",
                "import erp_sales.models\n",
            ),
            ("foreign_service_imports", "backend/models/src/erp_models/a.py", "from erp_sales.api import x\n"),
            ("top_level_layer_packages", "backend/sales/src/service/a.py", ""),
            ("services_missing_layers", "backend/stock/src/erp_stock/api/a.py", ""),
            ("lifecycle_offenders", f"{SERVICE}/service/a.py", "class A:\n    def run(self) -> None: ...\n"),
            ("lifecycle_offenders", "backend/shared/x/src/erp_x/a.py", "class A:\n    def start(self) -> None: ...\n"),
            ("lifecycle_offenders", f"{SERVICE}/service/a.py", "class A:\n    async def run(self) -> None: ...\n"),
            ("node_offenders", f"{SERVICE}/service/a.py", "class CheckNode:\n    async def run(self) -> None: ...\n"),
            ("models_outside_models", f"{SERVICE}/api/a.py", "class A(BaseModel): ...\n"),
            ("models_outside_models", "backend/shared/x/src/erp_x/a.py", "class A(BaseModel): ...\n"),
            ("models_outside_the_library", f"{SERVICE}/api/a.py", "class A(BaseModel): ...\n"),
            ("models_outside_the_library", "backend/shared/x/src/erp_x/a.py", "class A(RootModel): ...\n"),
            ("models_packages_outside_the_library", f"{SERVICE}/models/__init__.py", ""),
            ("models_packages_outside_the_library", "backend/shared/x/src/erp_x/models/__init__.py", ""),
            ("async_before_sync", f"{SERVICE}/service/a.py", f"class A:\n{HELPERS}{ASYNC_HELPER}{SYNC_HELPER}"),
            ("async_before_sync", f"{SERVICE}/service/a.py", f"class A:\n{PUBLIC}{ASYNC_PUBLIC}{SYNC_PUBLIC}"),
            ("async_before_sync", "tests/test_a.py", f"class TestA:\n{ASYNC_PUBLIC}{SYNC_PUBLIC}"),
            ("npm_scope_offenders", "frontend/packages/ui/package.json", '{"name": "@simple-erp/ui"}'),
            ("npm_scope_offenders", "frontend/backoffice/package.json", '{"name": "backoffice"}'),
            ("npm_scope_offenders", "frontend/portals/shop/package.json", '{"private": true}'),
            ("module_level_code", f"{SERVICE}/service/a.py", "LIMIT = 5\n"),
            ("module_level_code", f"{SERVICE}/service/a.py", "def a() -> None: ...\n"),
            ("module_level_code", f"{SERVICE}/models/a.py", "if True:\n    import os\n"),
            ("module_level_code", "backend/shared/x/src/erp_x/api/a.py", ROUTER_MODULE),
            ("module_level_code", "plugins/shop/src/erp_shop/api/a.py", ROUTER_MODULE),
            ("module_level_code", f"{SERVICE}/service/a.py", ROUTER_MODULE),
            ("module_level_code", f"{SERVICE}/api/v1/a.py", f"{ROUTER_MODULE}logger = getLogger(__name__)\n"),
            ("module_level_code", f"{SERVICE}/api/v1/a.py", f"{ROUTER_MODULE}def helper() -> None: ...\n"),
            ("module_level_code", f"{SERVICE}/api/v1/a.py", "router = APIRouter()\nrouter = APIRouter()\n"),
            ("module_level_code", f"{SERVICE}/api/v1/a.py", "@app.get('')\ndef a() -> None: ...\n"),
            ("module_level_code", f"{SERVICE}/api/app_factory.py", "def build() -> None: ...\n"),
            ("module_level_code", f"{SERVICE}/api/v1/dependencies.py", "def get_a() -> None: ...\n"),
            ("module_level_code", f"{SERVICE}/api/dependencies.py", "CACHE = {}\n"),
        ],
    )
    def test_each_rule_catches_its_violation(self, tmp_path: Path, rule: str, name: str, text: str) -> None:
        assert getattr(write(tmp_path, {name: text}), rule)()

    def test_the_routers_and_providers_of_a_service_api_are_the_only_module_level_code(self, tmp_path: Path) -> None:
        files = {
            f"{SERVICE}/api/v1/health.py": ROUTER_MODULE,
            f"{SERVICE}/api/v1/quotes/quotes.py": f'"""Quotes."""\n\n{ROUTER_MODULE}',
            f"{SERVICE}/api/dependencies.py": "def get_a() -> None: ...\n\n\nasync def get_b() -> None: ...\n",
            f"{SERVICE}/models/a.py": "from typing import TYPE_CHECKING\n\nif TYPE_CHECKING:\n    import os\n",
            f"{SERVICE}/models/exceptions/__init__.py": 'from x import A\n\n__all__ = ["A"]\n',
        }
        assert write(tmp_path, files).module_level_code() == []

    def test_the_module_level_offender_names_its_file_line_and_kind(self, tmp_path: Path) -> None:
        files = {f"{SERVICE}/api/v1/a.py": f"{ROUTER_MODULE}logger = getLogger(__name__)\n"}
        assert write(tmp_path, files).module_level_code() == [f"{SERVICE}/api/v1/a.py:12 Assign"]

    def test_async_methods_after_the_sync_ones_of_each_section_pass(self, tmp_path: Path) -> None:
        text = (
            "class A:\n    def __init__(self) -> None: ...\n\n"
            f"{HELPERS}{SYNC_HELPER}{ASYNC_HELPER}{PUBLIC}{SYNC_PUBLIC}    @property\n"
            f"    def e(self) -> int: ...\n\n{ASYNC_PUBLIC}"
        )
        assert write(tmp_path, {f"{SERVICE}/service/a.py": text}).async_before_sync() == []

    def test_the_offender_names_the_sync_method_and_its_section(self, tmp_path: Path) -> None:
        text = f"class A:\n{HELPERS}{SYNC_HELPER}{ASYNC_HELPER}{PUBLIC}{ASYNC_PUBLIC}{SYNC_PUBLIC}"
        assert write(tmp_path, {f"{SERVICE}/service/a.py": text}).async_before_sync() == [
            f"{SERVICE}/service/a.py:16 A.c after async d in Publicly Exposed Methods"
        ]

    def test_npm_packages_of_the_simpleerp_scope_pass(self, tmp_path: Path) -> None:
        files = {
            "frontend/packages/ui/package.json": '{"name": "@simpleerp/ui"}',
            "frontend/backoffice/package.json": '{"name": "@simpleerp/backoffice"}',
            "frontend/backoffice/node_modules/vue/package.json": '{"name": "vue"}',
            "package.json": '{"name": "simpleerp", "private": true}',
        }
        assert write(tmp_path, files).npm_scope_offenders() == []

    def test_the_offender_names_the_package_file_and_its_name(self, tmp_path: Path) -> None:
        files = {"frontend/packages/ui/package.json": '{"name": "@simple-erp/ui"}'}
        assert write(tmp_path, files).npm_scope_offenders() == ["frontend/packages/ui/package.json @simple-erp/ui"]

    def test_a_sixth_file_in_a_folder_is_caught(self, tmp_path: Path) -> None:
        files = {f"backend/sales/tests/service/test_{n}.py": "" for n in range(6)}
        files["backend/sales/tests/service/conftest.py"] = ""
        assert write(tmp_path, files).crowded_folders() == ["backend/sales/tests/service holds 6"]

    @pytest.mark.parametrize(
        ("name", "text"),
        [
            (f"{SERVICE}/api/a.py", "from erp_sales.service.quotes import QuoteService\nimport erp_models\n"),
            (f"{SERVICE}/service/a.py", "from erp_sales.storage import x\nfrom erp_sales.models import y\n"),
            (f"{SERVICE}/models/quote.py", "class Quote(BaseModel): ...\n"),
            ("backend/models/src/erp_models/sales/quote.py", "class Quote(BaseModel): ...\n"),
            ("backend/shared/x/src/erp_x/runner.py", "class Job(Runnable):\n    def run(self) -> None: ...\n"),
            (
                "backend/shared/x/src/erp_x/async_runner.py",
                "class Job(AsyncRunnable):\n    async def run(self) -> None: ...\n",
            ),
            (
                f"{SERVICE}/service/a.py",
                "from erp_lifecycle.runnables.runnable import Runnable\n"
                "from erp_lifecycle.runnables.async_runnable import AsyncRunnable\n\n"
                "class A(Runnable):\n    def run(self) -> None: ...\n\n"
                "class B(AsyncRunnable):\n    async def run(self) -> None: ...\n",
            ),
        ],
    )
    def test_what_the_layout_allows_passes(self, tmp_path: Path, name: str, text: str) -> None:
        scanner = write(tmp_path, {name: text})
        assert scanner.layer_imports() == []
        assert scanner.models_outside_models() == []
        assert scanner.lifecycle_offenders() == []
        assert scanner.foreign_service_imports() == []
