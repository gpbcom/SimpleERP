from __future__ import annotations

# Standard library imports
from typing import Optional

# Third-party imports
import pytest

# First-party imports
from erp_harness.layout.moves.dotted_names import DottedNames


class TestDottedNames:
    @pytest.mark.parametrize(
        ("path", "module"),
        [
            (
                "backend/shared/context/src/erp_context/models/context/user_context.py",
                "erp_context.models.context.user_context",
            ),
            ("backend/shared/context/src/erp_context/models/context", "erp_context.models.context"),
            ("backend/shared/context/src/erp_context/models/context/__init__.py", "erp_context.models.context"),
            ("backend/shared/context/src/erp_context", "erp_context"),
            ("backend/shared/context/tests/models/context/helpers.py", "tests.models.context.helpers"),
            ("backend/shared/context/tests/models", "tests.models"),
            ("tests/conventions/helpers.py", "tests.conventions.helpers"),
            ("tests/conventions", "tests.conventions"),
        ],
    )
    def test_a_path_under_src_or_tests_has_a_dotted_name(self, path: str, module: str) -> None:
        assert DottedNames().module_of(path) == module

    @pytest.mark.parametrize("path", ["docs/guide.py", "backend/shared/context/pyproject.toml", ".claude/scripts/a.py"])
    def test_a_path_under_no_src_or_tests_has_none(self, path: str) -> None:
        assert DottedNames().module_of(path) is None
        assert DottedNames().package_root_of(path) is None

    @pytest.mark.parametrize(
        ("path", "root"),
        [
            ("backend/shared/context/src/erp_context/models/user.py", "backend/shared/context"),
            ("backend/shared/context/tests/models/context/helpers.py", "backend/shared/context"),
            ("backend/models/src/erp_models/a.py", "backend/models"),
            ("tests/conventions/helpers.py", ""),
        ],
    )
    def test_the_package_root_is_the_folder_holding_src_or_tests(self, path: str, root: Optional[str]) -> None:
        assert DottedNames().package_root_of(path) == root
