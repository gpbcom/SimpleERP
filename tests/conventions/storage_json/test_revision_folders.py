from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Tuple

import pytest

from tests.conventions.helpers import is_migration_versions_folder, write_tree
from tests.conventions.logs.silent_functions.silent_function_scanner import SilentFunctionScanner


class TestRevisionFolders:
    """The tests of the ``*`` of ``MIGRATION_VERSIONS_PARTS``, which stands for any one schema folder.

    Attributes:
        REVISION (str): The path of a revision of the library, for the schema ``outbox``.
    """

    REVISION: ClassVar[str] = (
        "backend/shared/common-storage-lib/src/common_storage_lib/migrations/outbox/versions/v1.py"
    )

    @pytest.mark.parametrize(
        ("parts", "expected"),
        [
            (("migrations", "devops", "versions"), True),
            (("migrations", "outbox", "versions"), True),
            (("migrations", "versions"), False),
            (("migrations", "devops", "other"), False),
            (("tables", "devops", "versions"), False),
        ],
    )
    def test_any_schema_folder_matches_the_wildcard(self, parts: Tuple[str, ...], expected: bool) -> None:
        """Check that ``*`` reads as any one folder name and nothing else.

        Args:
            parts (Tuple[str, ...]): The folder names.
            expected (bool): Whether they match.
        """
        assert is_migration_versions_folder(parts) is expected

    def test_a_revision_of_any_schema_may_have_two_statements_without_a_log(self, tmp_path: Path) -> None:
        """Check that ``upgrade`` of a revision under ``migrations/outbox/versions`` is not reported as silent.

        Args:
            tmp_path (Path): The folder of the small tree.
        """
        source = "from __future__ import annotations\n\n\ndef upgrade() -> None:\n    first = 1\n    return first\n"
        write_tree(tmp_path, {self.REVISION: source})
        assert SilentFunctionScanner(tmp_path).breaches() == []
