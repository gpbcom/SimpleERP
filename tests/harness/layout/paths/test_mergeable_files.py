from __future__ import annotations

# Third-party imports
import pytest

# First-party imports
from erp_harness.layout.paths.mergeable_files import MergeableFiles

BASE = b"a\nb\n"


class TestMergeableFiles:
    """Tests of the files two tickets may both change, and of their merge."""

    @pytest.mark.parametrize(
        ("name", "expected"),
        [
            ("pyproject.toml", True),
            ("backend/devops/pyproject.toml", True),
            ("backend/devops/README.md", True),
            ("uv.lock", True),
            ("tests/contract/.graphify/graph.svg", True),
            ("backend/devops/src/erp_devops/api/dependencies.py", True),
            ("backend/devops/tests/api/openapi-before.json", True),
            ("backend/devops/src/erp_devops/api/v1/dependencies.py", False),
            ("frontend/backoffice/src/router/routes.ts", True),
            ("frontend/backoffice/src/navigation/items.ts", True),
            ("infra/compose/compose.yaml", True),
            ("infra/helm/Chart.yaml", True),
            ("infra/helm/values.yaml", True),
            ("frontend/backoffice/src/router/createBackofficeRouter.ts", False),
            ("infra/helm/charts/devops/values.yaml", False),
            ("package.json", False),
            ("pnpm-lock.yaml", False),
            ("backend/devops/src/erp_devops/api/app.py", False),
        ],
    )
    def test_only_lists_and_generated_files_are_mergeable(self, name: str, expected: bool) -> None:
        """Check that only the lists and the generated files may be changed by two tickets.

        Args:
            name (str): The file.
            expected (bool): Whether it is mergeable.
        """
        assert MergeableFiles().is_mergeable(name) is expected

    def test_lines_added_at_the_same_place_are_both_kept_develop_first(self) -> None:
        """Check that lines added at one place are all kept, those of ``develop`` first."""
        assert MergeableFiles().merge("README.md", BASE, b"a\nmine\nb\n", b"a\ntheirs\nb\n") == b"a\ntheirs\nmine\nb\n"

    def test_the_same_line_added_twice_is_kept_once(self) -> None:
        """Check that a line both versions added is kept once."""
        merged = MergeableFiles().merge("README.md", BASE, b"a\nsame\nmine\nb\n", b"a\nsame\ntheirs\nb\n")
        assert merged == b"a\nsame\ntheirs\nmine\nb\n"

    def test_a_line_both_changed_is_left_to_a_person(self) -> None:
        """Check that a line both versions changed is not merged."""
        assert MergeableFiles().merge("README.md", BASE, b"mine\nb\n", b"theirs\nb\n") is None

    def test_a_generated_file_takes_the_version_of_develop(self) -> None:
        """Check that a generated file takes the version of ``develop``."""
        assert MergeableFiles().merge("uv.lock", BASE, b"mine\n", b"theirs\n") == b"theirs\n"

    def test_a_file_one_side_deleted_is_left_to_a_person(self) -> None:
        """Check that a file one version deleted is not merged."""
        assert MergeableFiles().merge("README.md", BASE, None, b"theirs\n") is None
