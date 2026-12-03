from __future__ import annotations

import pytest

from erp_harness.plans.paths.plan_file_globs import PlanFileGlobs

MODELS = "backend/models/src/erp_models"


class TestPlanFileGlobs:
    @pytest.mark.parametrize(
        ("entry", "name"),
        [
            (f"{MODELS}/**", f"{MODELS}/catalogs/country/__init__.py"),
            ("backend/shared/*/src/**", "backend/shared/erp_lifecycle/src/erp_lifecycle/runnable.py"),
            ("tests/test_*.py", "tests/test_one.py"),
            (f"{MODELS}/", f"{MODELS}/ids.py"),
            (f"{MODELS}/ids.py", f"{MODELS}/ids.py"),
        ],
    )
    def test_an_entry_covers_what_it_names_holds_or_matches(self, entry: str, name: str) -> None:
        assert PlanFileGlobs().covers(entry, name)

    @pytest.mark.parametrize(
        ("entry", "name"),
        [
            (f"{MODELS}/**", "backend/models/tests/test_ids.py"),
            ("backend/shared/*/src/**", "backend/shared/erp_lifecycle/tests/test_runnable.py"),
            ("tests/test_*.py", "tests/sub/test_one.py"),
            (MODELS, f"{MODELS}_old/ids.py"),
            ("", f"{MODELS}/ids.py"),
        ],
    )
    def test_an_entry_does_not_cover_a_path_beside_it(self, entry: str, name: str) -> None:
        assert not PlanFileGlobs().covers(entry, name)

    @pytest.mark.parametrize(
        ("entry", "owned"),
        [
            (f"{MODELS}/**", MODELS),
            ("records/**/*.py", "records"),
            ("backend/shared/*/src/**", "backend/shared/*/src"),
            (f"{MODELS}/", MODELS),
            (f"{MODELS}/ids.py", f"{MODELS}/ids.py"),
        ],
    )
    def test_an_entry_owns_its_folder_without_its_trailing_glob(self, entry: str, owned: str) -> None:
        assert PlanFileGlobs().owned_folder(entry) == owned
