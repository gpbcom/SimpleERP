from __future__ import annotations

# Standard library imports
from pathlib import Path
from typing import ClassVar, Dict, List

# Third-party imports
import pytest

# First-party imports
from erp_harness.layout.models.exceptions import SEModuleMoveConflictError
from erp_harness.layout.models.module_move import ModuleMove
from erp_harness.layout.moves.module_mover import ModuleMover


class TestModuleMover:
    CONTEXT: ClassVar[str] = "backend/shared/context"
    MODELS: ClassVar[str] = "backend/models/src/erp_models"
    TREE: ClassVar[Dict[str, str]] = {
        "backend/shared/context/src/erp_context/__init__.py": "",
        "backend/shared/context/src/erp_context/models/__init__.py": ("from .user import User\n"),
        "backend/shared/context/src/erp_context/models/user.py": "class User:\n    pass\n",
        "backend/shared/context/src/erp_context/legacy/token.py": "class Token:\n    pass\n",
        "backend/shared/context/tests/helpers.py": "VALUE = 1\n",
        "backend/shared/context/tests/test_user.py": "from tests.helpers import VALUE\n",
        "backend/billing/src/erp_billing/service/invoice.py": (
            "from erp_context.models.user import User\n"
            "from erp_context.legacy.token import Token\n"
            "from erp_context.models import User as Again\n"
        ),
        "backend/billing/tests/helpers.py": "OTHER = 2\n",
        "backend/billing/tests/test_invoice.py": "from tests.helpers import OTHER\n",
        "tests/helpers.py": "ROOT = 3\n",
        "tests/test_root.py": "from tests.helpers import ROOT\n",
        "backend/models/src/erp_models/__init__.py": "",
        "backend/billing/node_modules/x/erp.py": "from erp_context.models.user import User\n",
        "backend/billing/worktrees/w/erp.py": "from erp_context.models.user import User\n",
    }

    @pytest.fixture
    def a_root(self, tmp_path: Path) -> Path:
        for name, text in self.TREE.items():
            (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
            (tmp_path / name).write_text(text, encoding="utf-8")
        return tmp_path

    def file_move(self) -> ModuleMove:
        return ModuleMove(
            source=f"{self.CONTEXT}/src/erp_context/models/user.py",
            target=f"{self.MODELS}/context/user.py",
        )

    def read(self, root: Path, relative: str) -> str:
        return (root / relative).read_text(encoding="utf-8")

    def test_a_file_move_relocates_it_and_rewrites_an_importer_of_another_package(self, a_root: Path) -> None:
        changed = ModuleMover(a_root).apply([self.file_move()])
        assert not (a_root / f"{self.CONTEXT}/src/erp_context/models/user.py").exists()
        assert self.read(a_root, f"{self.MODELS}/context/user.py") == "class User:\n    pass\n"
        importer = self.read(a_root, "backend/billing/src/erp_billing/service/invoice.py")
        assert "from erp_models.context.user import User\n" in importer
        assert "from erp_context.models.user" not in importer
        assert f"{self.MODELS}/context/user.py" in changed
        assert "backend/billing/src/erp_billing/service/invoice.py" in changed
        assert changed == sorted(changed)

    def test_a_name_re_exported_by_the_old_package_follows_its_module(self, a_root: Path) -> None:
        ModuleMover(a_root).apply([self.file_move()])
        importer = self.read(a_root, "backend/billing/src/erp_billing/service/invoice.py")
        assert "from erp_models.context.user import User as Again\n" in importer

    def test_a_folder_move_relocates_the_whole_package_and_rewrites_its_importers(self, a_root: Path) -> None:
        move = ModuleMove(source=f"{self.CONTEXT}/src/erp_context/models", target=f"{self.MODELS}/context")
        changed = ModuleMover(a_root).apply([move])
        assert not (a_root / f"{self.CONTEXT}/src/erp_context/models").exists()
        assert (a_root / f"{self.MODELS}/context/user.py").is_file()
        assert (a_root / f"{self.MODELS}/context/__init__.py").is_file()
        importer = self.read(a_root, "backend/billing/src/erp_billing/service/invoice.py")
        assert "from erp_models.context.user import User\n" in importer
        assert "backend/billing/src/erp_billing/service/invoice.py" in changed

    def test_the_rewriter_maps_modules_and_re_exported_names_before_the_move(self, a_root: Path) -> None:
        rewriter = ModuleMover(a_root).rewriter([self.file_move()])
        assert rewriter.rewrite("import erp_context.models.user\n") == "import erp_models.context.user\n"
        assert rewriter.rewrite("from erp_context.models import User\n") == "from erp_models.context.user import User\n"

    def test_an_empty_init_is_created_in_each_new_src_package_folder(self, a_root: Path) -> None:
        move = ModuleMove(
            source=f"{self.CONTEXT}/src/erp_context/models/user.py",
            target=f"{self.MODELS}/context/kinds/user.py",
        )
        ModuleMover(a_root).apply([move])
        for folder in ("context", "context/kinds"):
            assert self.read(a_root, f"{self.MODELS}/{folder}/__init__.py") == ""

    def test_no_init_is_created_in_a_new_tests_folder(self, a_root: Path) -> None:
        move = ModuleMove(
            source=f"{self.CONTEXT}/tests/helpers.py",
            target=f"{self.CONTEXT}/tests/models/helpers.py",
        )
        ModuleMover(a_root).apply([move])
        assert (a_root / f"{self.CONTEXT}/tests/models/helpers.py").is_file()
        assert not (a_root / f"{self.CONTEXT}/tests/models/__init__.py").exists()

    def test_a_source_folder_left_empty_is_removed(self, a_root: Path) -> None:
        move = ModuleMove(
            source=f"{self.CONTEXT}/src/erp_context/legacy/token.py",
            target=f"{self.MODELS}/context/token.py",
        )
        ModuleMover(a_root).apply([move])
        assert not (a_root / f"{self.CONTEXT}/src/erp_context/legacy").exists()
        assert (a_root / f"{self.CONTEXT}/src/erp_context/__init__.py").is_file()

    def test_a_tests_import_is_rewritten_only_in_the_files_of_the_package_root_of_the_move(self, a_root: Path) -> None:
        move = ModuleMove(
            source=f"{self.CONTEXT}/tests/helpers.py",
            target=f"{self.CONTEXT}/tests/models/helpers.py",
        )
        ModuleMover(a_root).apply([move])
        assert self.read(a_root, f"{self.CONTEXT}/tests/test_user.py") == "from tests.models.helpers import VALUE\n"
        assert self.read(a_root, "backend/billing/tests/test_invoice.py") == "from tests.helpers import OTHER\n"
        assert self.read(a_root, "tests/test_root.py") == "from tests.helpers import ROOT\n"

    def test_the_root_tests_move_rewrites_only_the_root_tests_files(self, a_root: Path) -> None:
        move = ModuleMove(source="tests/helpers.py", target="tests/shared/helpers.py")
        ModuleMover(a_root).apply([move])
        assert self.read(a_root, "tests/test_root.py") == "from tests.shared.helpers import ROOT\n"
        assert self.read(a_root, f"{self.CONTEXT}/tests/test_user.py") == "from tests.helpers import VALUE\n"

    def test_a_python_file_under_a_skipped_folder_is_left_alone(self, a_root: Path) -> None:
        ModuleMover(a_root).apply([self.file_move()])
        for skipped in ("node_modules/x", "worktrees/w"):
            text = self.read(a_root, f"backend/billing/{skipped}/erp.py")
            assert text == "from erp_context.models.user import User\n"

    def test_a_second_apply_changes_nothing_and_returns_nothing(self, a_root: Path) -> None:
        mover = ModuleMover(a_root)
        assert mover.apply([self.file_move()]) != []
        before = self.read(a_root, "backend/billing/src/erp_billing/service/invoice.py")
        assert ModuleMover(a_root).apply([self.file_move()]) == []
        assert self.read(a_root, "backend/billing/src/erp_billing/service/invoice.py") == before

    def test_pending_lists_the_moves_to_do_and_skips_the_done_ones(self, a_root: Path) -> None:
        done = ModuleMove(source=f"{self.CONTEXT}/src/erp_context/gone.py", target=f"{self.CONTEXT}/tests/helpers.py")
        todo = self.file_move()
        assert ModuleMover(a_root).pending([done, todo]) == [todo]

    @pytest.mark.parametrize(
        ("source", "target"),
        [
            ("backend/shared/context/src/erp_context/absent.py", "backend/models/src/erp_models/absent.py"),
            ("backend/shared/context/tests/helpers.py", "backend/shared/context/tests/test_user.py"),
        ],
    )
    def test_a_move_whose_source_and_target_are_both_missing_or_both_present_is_a_conflict(
        self, a_root: Path, source: str, target: str
    ) -> None:
        with pytest.raises(SEModuleMoveConflictError):
            ModuleMover(a_root).pending([ModuleMove(source=source, target=target)])

    def test_two_moves_to_one_target_are_a_conflict(self, a_root: Path) -> None:
        moves = [
            self.file_move(),
            ModuleMove(
                source=f"{self.CONTEXT}/src/erp_context/legacy/token.py", target=f"{self.MODELS}/context/user.py"
            ),
        ]
        with pytest.raises(SEModuleMoveConflictError):
            ModuleMover(a_root).pending(moves)

    def test_apply_refuses_a_conflict_and_changes_nothing(self, a_root: Path) -> None:
        moves = [
            self.file_move(),
            ModuleMove(source="backend/shared/context/src/erp_context/absent.py", target=f"{self.MODELS}/absent.py"),
        ]
        with pytest.raises(SEModuleMoveConflictError):
            ModuleMover(a_root).apply(moves)
        assert (a_root / f"{self.CONTEXT}/src/erp_context/models/user.py").is_file()
        assert not (a_root / f"{self.MODELS}/context").exists()

    def test_the_scanned_and_skipped_folders_are_the_pinned_ones(self) -> None:
        assert ModuleMover.SCANNED == ("backend", "plugins", "sdk", "tests")
        assert ModuleMover.SKIPPED == frozenset({".git", ".venv", "node_modules", "__pycache__", "worktrees"})  # noqa: SIM300

    def test_pending_returns_a_list_of_module_moves(self, a_root: Path) -> None:
        result: List[ModuleMove] = ModuleMover(a_root).pending([self.file_move()])
        assert result == [self.file_move()]
