"""The transition lists of ``tests/conventions/helpers.py`` are gone, and what stays reads the D576 layout only."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, List, Tuple

import pytest

from tests.conventions import helpers
from tests.conventions.helpers import (
    BACKEND_NON_SERVICE_FOLDERS,
    ENTITY_NAMED_FILES,
    FORCED_ANNOTATIONS,
    SERVICE_LAYERS,
    SOURCE_GLOBS,
    TEST_GLOBS,
    service_folders,
)


class TestTransitionRemoved:
    REMOVED: ClassVar[List[str]] = [
        "LAYOUT_PENDING",
        "SHAPES_PENDING",
        "ENTITY_LAYERS_PENDING",
        "SERVICES_FOLDER",
        "layout_pending",
        "shapes_pending",
        "layout_converted",
        "CLOSED_SERVICES",
        "closed_service",
        "OPEN_SERVICE_LAYERS",
    ]
    ENTITY_FILES: ClassVar[Dict[str, str]] = {
        "backend/models/src/erp_models/records/request/bug_or_feature_request/bug_or_feature_request.py": "BugOrFeatureRequest",  # noqa: E501
        "backend/models/tests/records/request/bug_or_feature_request/test_bug_or_feature_request.py": "BugOrFeatureRequest",  # noqa: E501
        "backend/models/src/erp_models/schema/responses/request/public_request/public_request.py": "PublicRequest",  # noqa: E501
        "backend/models/tests/schema/responses/request/public_request/test_public_request.py": "PublicRequest",  # noqa: E501
        "backend/models/src/erp_models/testing/stand_in/stand_in_request.py": "StandInRequest",
        "backend/models/tests/testing/stand_in/test_stand_in_request.py": "StandInRequest",
    }

    def write(self, root: Path, files: List[str]) -> Path:
        for name in files:
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text("FROM scratch\n", encoding="utf-8")
        return root

    @pytest.mark.parametrize("name", REMOVED)
    def test_the_transition_name_is_no_longer_defined(self, name: str) -> None:
        assert not hasattr(helpers, name)

    def test_only_the_models_and_the_shared_libraries_are_no_service_folder(self) -> None:
        assert frozenset({"models", "shared"}) == BACKEND_NON_SERVICE_FOLDERS

    @pytest.mark.parametrize("globs", [SOURCE_GLOBS, TEST_GLOBS], ids=["sources", "tests"])
    def test_no_glob_names_the_folder_of_the_old_layout(self, globs: Tuple[str, ...]) -> None:
        assert [glob for glob in globs if "backend/services" in glob] == []
        assert any(glob.startswith("backend/*/") for glob in globs)

    def test_a_service_is_a_backend_folder_holding_a_dockerfile_and_nothing_else(self, tmp_path: Path) -> None:
        root = self.write(
            tmp_path,
            [
                "backend/sales/Dockerfile",
                "backend/stock/Dockerfile",
                "backend/billing/pyproject.toml",
                "backend/models/Dockerfile",
                "backend/shared/Dockerfile",
                "backend/.graphify/Dockerfile",
                "backend/_template/Dockerfile",
                "backend/services/legacy/Dockerfile",
            ],
        )
        found = [folder.relative_to(root).as_posix() for folder in service_folders(root)]
        assert found == ["backend/sales", "backend/stock"]

    def test_the_forced_annotations_are_a_frozen_set_of_names(self) -> None:
        assert isinstance(FORCED_ANNOTATIONS, frozenset)
        assert all(isinstance(name, str) and name for name in FORCED_ANNOTATIONS)

    def test_the_entity_named_files_are_the_six_of_d579(self) -> None:
        assert ENTITY_NAMED_FILES == self.ENTITY_FILES

    def test_a_service_package_holds_api_service_and_storage_as_its_layers(self) -> None:
        assert SERVICE_LAYERS == ("api", "service", "storage")
