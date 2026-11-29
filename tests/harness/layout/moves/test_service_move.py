from __future__ import annotations

# Standard library imports
from pathlib import Path

# Third-party imports
import pytest

# First-party imports
from erp_harness.layout.models.exceptions import SEServiceMoveError
from erp_harness.layout.models.service_move_report import ServiceMoveReport
from erp_harness.layout.moves.service_move import ServiceMove

D576_PAGE = "docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md"
MOVES = [
    ("backend/services/devops", "backend/devops"),
    ("backend/services/platform", "backend/platform"),
]


class TestServiceMove:
    def test_services_lists_only_the_folders_holding_a_dockerfile(self, a_tree: Path) -> None:
        (a_tree / "backend/services/notes").mkdir()
        (a_tree / "backend/services/notes/README.md").write_text("# Not a service\n", encoding="utf-8")
        assert ServiceMove(a_tree).services() == ["backend/services/devops", "backend/services/platform"]

    def test_move_renames_the_services_and_returns_the_sorted_pairs(self, a_tree: Path) -> None:
        assert ServiceMove(a_tree).move() == MOVES
        assert (a_tree / "backend/platform/Dockerfile").is_file()
        assert (a_tree / "backend/devops/pyproject.toml").is_file()
        assert not (a_tree / "backend/services/platform").exists()

    def test_a_second_move_returns_nothing(self, a_tree: Path) -> None:
        ServiceMove(a_tree).move()
        assert ServiceMove(a_tree).move() == []

    def test_move_refuses_and_moves_nothing_when_a_target_exists(self, a_tree: Path) -> None:
        (a_tree / "backend/devops").mkdir()
        with pytest.raises(SEServiceMoveError):
            ServiceMove(a_tree).move()
        assert (a_tree / "backend/services/platform/Dockerfile").is_file()
        assert (a_tree / "backend/services/devops/Dockerfile").is_file()
        assert not (a_tree / "backend/platform").exists()

    def test_relink_keeps_every_relative_link_opening_the_same_file(self, a_tree: Path) -> None:
        move = ServiceMove(a_tree)
        changed = move.relink(move.move())
        assert changed == ["backend/devops/README.md", "backend/platform/README.md"]
        text = (a_tree / "backend/platform/README.md").read_text(encoding="utf-8")
        assert "(../../docs/a.md)" in text
        assert "(../models/README.md)" in text
        assert "(../devops/README.md)" in text
        assert "(pyproject.toml)" in text
        assert 'href="../../docs/a.md"' in text
        assert "../../../docs" not in text
        assert "(../platform/README.md)" in (a_tree / "backend/devops/README.md").read_text(encoding="utf-8")

    @pytest.mark.parametrize(
        ("text", "expected"),
        [
            ("see backend/services/platform/x\n", "see backend/platform/x\n"),
            ("see backend/services/<service>/\n", "see backend/<service>/\n"),
            ("see /backend/services/*\n", "see /backend/*\n"),
            ("a\r\nbackend/services/platform/x\r\n", "a\r\nbackend/platform/x\r\n"),
            ("backend/services/devops and backend/devops\n", "backend/services/devops and backend/devops\n"),
            ("the `backend/services` folder\n", "the `backend/services` folder\n"),
        ],
    )
    def test_rewrite_text_turns_the_old_paths_into_the_new_ones(self, a_tree: Path, text: str, expected: str) -> None:
        assert ServiceMove(a_tree).rewrite_text(text) == expected

    def test_rewrite_changes_the_files_of_the_scope_only(self, a_tree: Path) -> None:
        changed = ServiceMove(a_tree).rewrite()
        assert "docs/a.md" in changed
        assert "backend/services/README.md" in changed
        assert changed == sorted(changed)
        assert (a_tree / "docs/a.md").read_text(encoding="utf-8") == "See backend/platform/x and /backend/devops/y.\n"
        for name in (D576_PAGE, "docs/tickets/T9.99/TICKET.md", ".claude/x.md", "tests/harness/x.py"):
            assert "backend/services/platform/x" in (a_tree / name).read_text(encoding="utf-8")
            assert name not in changed
        node_module = a_tree / "frontend/node_modules/x/README.md"
        assert "backend/services/platform/x" in node_module.read_text(encoding="utf-8")

    def test_rewrite_leaves_a_skipped_file_untouched(self, a_tree: Path) -> None:
        changed = ServiceMove(a_tree, skipped=["docs/a.md"]).rewrite()
        assert "docs/a.md" not in changed
        assert "backend/services/platform/x" in (a_tree / "docs/a.md").read_text(encoding="utf-8")

    def test_rewrite_leaves_a_file_that_is_not_utf8_as_it_is(self, a_tree: Path) -> None:
        (a_tree / "docs/binary.md").write_bytes(b"\xff\xfe backend/services/platform/x\n")
        assert "docs/binary.md" not in ServiceMove(a_tree).rewrite()
        assert (a_tree / "docs/binary.md").read_bytes() == b"\xff\xfe backend/services/platform/x\n"

    def test_rewrite_with_tickets_changes_only_the_documents_of_those_tickets(self, a_tree: Path) -> None:
        changed = ServiceMove(a_tree).rewrite(tickets=["T9.99"])
        assert changed == ["docs/tickets/T9.99/TICKET.md"]
        assert "backend/platform/x" in (a_tree / "docs/tickets/T9.99/TICKET.md").read_text(encoding="utf-8")
        assert "backend/services/platform/x" in (a_tree / "docs/a.md").read_text(encoding="utf-8")

    def test_remaining_reports_a_bare_backend_services_line(self, a_tree: Path) -> None:
        (a_tree / "docs/b.md").write_text("first\nthe `backend/services` folder\n", encoding="utf-8")
        assert ServiceMove(a_tree).remaining() == ["docs/b.md:2: the `backend/services` folder"]

    def test_remaining_is_empty_when_every_path_was_rewritten(self, a_tree: Path) -> None:
        move = ServiceMove(a_tree)
        move.rewrite()
        assert move.remaining() == []

    def test_apply_moves_relinks_and_rewrites_and_a_second_apply_does_nothing(self, a_tree: Path) -> None:
        first = ServiceMove(a_tree).apply()
        assert isinstance(first, ServiceMoveReport)
        assert first.moved == tuple(MOVES)
        assert first.relinked == ("backend/devops/README.md", "backend/platform/README.md")
        assert "docs/a.md" in first.rewritten
        assert first.remaining == ()
        second = ServiceMove(a_tree).apply()
        assert second.moved == ()
        assert second.relinked == ()
        assert second.rewritten == ()
        assert second.remaining == ()
