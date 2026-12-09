from __future__ import annotations

import ast
from pathlib import Path
from typing import ClassVar, List

import pytest

from tests.conventions.helpers import ROOT


class TestDomainLayout:
    SERVICE: ClassVar[Path] = ROOT / "backend/devops/src/erp_devops/service"
    RECORDS: ClassVar[Path] = ROOT / "backend/models/src/erp_models/records"

    def class_names(self, path: Path) -> List[str]:
        tree = ast.parse(path.read_text(encoding="utf-8"))
        return [node.name for node in ast.walk(tree) if isinstance(node, ast.ClassDef)]

    def method_names(self, path: Path, class_name: str) -> List[str]:
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef) and node.name == class_name:
                return [item.name for item in node.body if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef))]
        return []

    def test_the_health_data_guard_is_in_its_utils_folder(self) -> None:
        guard = self.SERVICE / "platform/utils/guard.py"
        assert guard.is_file()
        assert "HealthDataGuard" in self.class_names(guard)

    def test_the_health_data_guard_folder_is_gone(self) -> None:
        assert not (self.SERVICE / "health_data_guard").exists()

    def test_the_health_data_guard_has_left_its_old_file(self) -> None:
        assert not (self.SERVICE / "health_data_guard/health_data_guard.py").exists()

    @pytest.mark.parametrize(
        ("relative", "class_name"),
        [
            ("github/user/ticket/ticket.py", "UserTicketService"),
            ("github/user/feature.py", "UserFeatureService"),
        ],
    )
    def test_the_github_user_services_are_in_the_domain_tree(self, relative: str, class_name: str) -> None:
        path = self.SERVICE / relative
        assert path.is_file()
        assert class_name in self.class_names(path)

    def test_the_user_ticket_service_keeps_its_draft_method(self) -> None:
        path = self.SERVICE / "github/user/ticket/ticket.py"
        assert "draft" in self.method_names(path, "UserTicketService")

    def test_the_user_ticket_record_is_in_the_github_domain(self) -> None:
        assert (self.RECORDS / "github/user/ticket/ticket.py").is_file()

    @pytest.mark.parametrize("old", ["user_ticket", "user_feature"])
    def test_the_old_service_folders_are_gone(self, old: str) -> None:
        assert not (self.SERVICE / old).exists()

    def test_the_old_user_ticket_records_folder_is_gone(self) -> None:
        assert not (self.RECORDS / "user_ticket").exists()

    def test_the_ticket_draft_has_no_file_of_its_own(self) -> None:
        assert not (self.SERVICE / "github/user/ticket/draft.py").exists()
