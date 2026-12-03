"""The internal-helper rule reports each method under the helpers banner whose name has no leading underscore."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar, List

import pytest

from tests.conventions.banners.internal_helper_scanner import InternalHelperScanner


class TestInternalHelperScanner:
    HEAD: ClassVar[str] = "from __future__ import annotations\n\n\nclass Thing:\n"
    HELPERS: ClassVar[str] = (
        "    ############################\n    # Internal Helpers Methods #\n    ############################\n\n"
    )
    PUBLIC: ClassVar[str] = (
        "    ###########################\n    # Publicly Exposed Methods #\n    ###########################\n\n"
    )

    def scan(self, root: Path, body: str, name: str = "backend/svc/src/pkg/thing.py") -> List[str]:
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(self.HEAD + body, encoding="utf-8")
        return InternalHelperScanner(root).breaches()

    def test_the_banners_are_the_ones_of_the_file_shape(self) -> None:
        assert InternalHelperScanner.BANNER == "Internal Helpers Methods"
        assert InternalHelperScanner.PUBLIC_BANNER == "Publicly Exposed Methods"

    def test_an_empty_tree_has_no_breach(self, tmp_path: Path) -> None:
        assert InternalHelperScanner(tmp_path).breaches() == []

    def test_a_helper_without_an_underscore_is_reported(self, tmp_path: Path) -> None:
        body = self.HELPERS + "    def collect(self) -> None:\n        return None\n"
        assert self.scan(tmp_path, body) == ["backend/svc/src/pkg/thing.py:9 Thing.collect"]

    def test_a_helper_with_an_underscore_is_not_reported(self, tmp_path: Path) -> None:
        assert self.scan(tmp_path, self.HELPERS + "    def _collect(self) -> None:\n        return None\n") == []

    def test_public_methods_above_and_below_the_banners_are_not_reported(self, tmp_path: Path) -> None:
        body = (
            "    def above(self) -> None:\n        return None\n\n"
            + self.HELPERS
            + "    def _help(self) -> None:\n        return None\n\n"
            + self.PUBLIC
            + "    def below(self) -> None:\n        return None\n"
        )
        assert self.scan(tmp_path, body) == []

    def test_a_helper_after_the_public_banner_is_not_checked_as_a_helper(self, tmp_path: Path) -> None:
        body = self.PUBLIC + "    def run(self) -> None:\n        return None\n"
        assert self.scan(tmp_path, body) == []

    @pytest.mark.parametrize("keyword", ["def", "async def"])
    def test_sync_and_async_helpers_are_checked_alike(self, tmp_path: Path, keyword: str) -> None:
        body = self.HELPERS + f"    {keyword} fetch(self) -> None:\n        return None\n"
        assert self.scan(tmp_path, body) == ["backend/svc/src/pkg/thing.py:9 Thing.fetch"]

    @pytest.mark.parametrize("decorator", ["field_validator", "model_validator"])
    def test_a_validator_under_the_banner_is_reported(self, tmp_path: Path, decorator: str) -> None:
        body = (
            self.HELPERS
            + f'    @{decorator}("x", mode="before")\n    def validate_x(self) -> None:\n        return None\n'
        )
        assert self.scan(tmp_path, body) == ["backend/svc/src/pkg/thing.py:10 Thing.validate_x"]

    def test_a_class_without_banners_is_ignored(self, tmp_path: Path) -> None:
        assert self.scan(tmp_path, "    def collect(self) -> None:\n        return None\n") == []

    def test_a_file_of_the_tests_folder_is_scanned(self, tmp_path: Path) -> None:
        body = self.HELPERS + "    def collect(self) -> None:\n        return None\n"
        assert self.scan(tmp_path, body, "tests/unit/thing.py") == ["tests/unit/thing.py:9 Thing.collect"]

    def test_a_virtual_environment_is_left_out(self, tmp_path: Path) -> None:
        body = self.HELPERS + "    def collect(self) -> None:\n        return None\n"
        assert self.scan(tmp_path, body, "backend/svc/.venv/lib/thing.py") == []

    def test_the_result_is_sorted(self, tmp_path: Path) -> None:
        body = self.HELPERS + "    def beta(self) -> None:\n        return None\n"
        self.scan(tmp_path, body, "backend/svc/src/pkg/b.py")
        found = self.scan(tmp_path, body, "backend/svc/src/pkg/a.py")
        assert found == sorted(found)
        assert len(found) == 2
