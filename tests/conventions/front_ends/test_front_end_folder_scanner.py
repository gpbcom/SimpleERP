from __future__ import annotations

from pathlib import Path
from typing import List, Optional

import pytest

from tests.conventions.front_ends.front_end_folder_scanner import FrontEndFolderScanner

LAYERS = ["api", "components", "composables", "stores", "views", "locales"]
APPS = ["frontend/devops", "frontend/portals/customer"]
PASSING = [
    "src/views/triages/TriageBoardView.vue",
    "src/api/triages/triagesClient.ts",
    "src/stores/triages/triageBoard.ts",
    "src/locales/triages/en.json",
    "src/components/shared/StateBadge.vue",
    "src/composables/shared/useOnline.ts",
    "src/views/agentTeam/shared/deep/Panel.vue",
    "src/app/App.ts",
    "src/router/index.ts",
    "src/i18n/index.ts",
    "src/main.ts",
    "e2e/triages.spec.ts",
]


class TestFrontEndFolderScanner:
    def build(self, tmp_path: Path, files: List[str], apps: Optional[List[str]] = None) -> Path:
        for app in APPS if apps is None else apps:
            (tmp_path / app).mkdir(parents=True, exist_ok=True)
            (tmp_path / app / "package.json").write_text('{"name": "@simpleerp/app"}\n', encoding="utf-8")
        for name in files:
            (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
            (tmp_path / name).write_text("// file\n", encoding="utf-8")
        return tmp_path

    @pytest.mark.parametrize("layer", LAYERS)
    @pytest.mark.parametrize("app", APPS)
    def test_a_file_directly_in_a_layer_folder_is_reported(self, tmp_path: Path, app: str, layer: str) -> None:
        path = f"{app}/src/{layer}/Thing.vue"
        root = self.build(tmp_path, [path])
        assert FrontEndFolderScanner(root).files_outside_entity_folders() == [path]

    @pytest.mark.parametrize("name", PASSING)
    def test_a_file_in_an_entity_folder_or_outside_the_layers_passes(self, tmp_path: Path, name: str) -> None:
        root = self.build(tmp_path, [f"{app}/{name}" for app in APPS])
        assert FrontEndFolderScanner(root).files_outside_entity_folders() == []

    def test_a_tree_that_follows_both_rules_passes(self, tmp_path: Path) -> None:
        scanner = FrontEndFolderScanner(self.build(tmp_path, [f"{APPS[0]}/{name}" for name in PASSING]))
        assert scanner.files_outside_entity_folders() == []
        assert scanner.duplicate_names() == []

    def test_the_reports_are_sorted(self, tmp_path: Path) -> None:
        paths = [
            "frontend/portals/customer/src/views/B.vue",
            "frontend/devops/src/api/c.ts",
            "frontend/devops/src/api/a.ts",
        ]
        found = FrontEndFolderScanner(self.build(tmp_path, paths)).files_outside_entity_folders()
        assert found == sorted(paths)

    def test_the_shared_packages_are_left_out(self, tmp_path: Path) -> None:
        root = self.build(
            tmp_path,
            ["frontend/packages/ui/src/components/Button.vue", "frontend/packages/ui/src/views/Button.vue"],
            apps=["frontend/packages/ui"],
        )
        scanner = FrontEndFolderScanner(root)
        assert scanner.files_outside_entity_folders() == []
        assert scanner.duplicate_names() == []

    def test_a_folder_without_a_package_json_is_not_an_app(self, tmp_path: Path) -> None:
        root = self.build(tmp_path, ["frontend/notes/src/views/Note.vue"], apps=[])
        assert FrontEndFolderScanner(root).files_outside_entity_folders() == []

    def test_an_app_without_a_src_folder_is_left_out(self, tmp_path: Path) -> None:
        root = self.build(tmp_path, ["frontend/devops/views/Note.vue"])
        assert FrontEndFolderScanner(root).files_outside_entity_folders() == []

    def test_two_files_of_one_name_in_one_app_are_reported_with_their_paths(self, tmp_path: Path) -> None:
        first = "frontend/devops/src/components/shared/StateBadge.vue"
        second = "frontend/devops/src/views/agentTeam/shared/StateBadge.vue"
        third = "frontend/devops/src/work/StateBadge.vue"
        root = self.build(tmp_path, [third, second, first])
        found = FrontEndFolderScanner(root).duplicate_names()
        assert found == [f"frontend/devops: StateBadge.vue: {first}, {second}, {third}"]

    def test_two_index_files_are_not_a_duplicate(self, tmp_path: Path) -> None:
        paths = ["frontend/devops/src/router/index.ts", "frontend/devops/src/i18n/index.ts"]
        assert FrontEndFolderScanner(self.build(tmp_path, paths)).duplicate_names() == []

    def test_two_index_files_of_another_kind_are_a_duplicate(self, tmp_path: Path) -> None:
        paths = ["frontend/devops/src/router/index.vue", "frontend/devops/src/i18n/index.vue"]
        assert len(FrontEndFolderScanner(self.build(tmp_path, paths)).duplicate_names()) == 1

    def test_the_same_name_in_two_apps_is_not_a_duplicate(self, tmp_path: Path) -> None:
        paths = [f"{app}/src/components/shared/StateBadge.vue" for app in APPS]
        assert FrontEndFolderScanner(self.build(tmp_path, paths)).duplicate_names() == []

    def test_a_name_shared_with_a_file_outside_src_is_not_a_duplicate(self, tmp_path: Path) -> None:
        paths = ["frontend/devops/src/components/shared/StateBadge.vue", "frontend/devops/e2e/StateBadge.vue"]
        assert FrontEndFolderScanner(self.build(tmp_path, paths)).duplicate_names() == []

    def test_the_duplicates_of_two_apps_are_sorted(self, tmp_path: Path) -> None:
        paths = [f"{app}/src/{folder}/Dup.vue" for app in reversed(APPS) for folder in ("a", "b")]
        found = FrontEndFolderScanner(self.build(tmp_path, paths)).duplicate_names()
        assert len(found) == 2
        assert found == sorted(found)
