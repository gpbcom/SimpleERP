from __future__ import annotations

from pathlib import Path
from typing import ClassVar

from tests.conventions.data_model.library.outbox_section import OutboxSection


class TestOutboxSection:
    """The tests of the reader of the outbox section of the data-model README.

    Attributes:
        TEXT (ClassVar[str]): A README with an outbox section.
    """

    TEXT: ClassVar[str] = (
        "# Data model\n\n## The outbox, in every schema\n\nText.\n\n"
        "| Column | Type | Empty | Rule |\n|---|---|---|---|\n"
        "| `sequence` | `bigint` | no | given |\n| `published_at` | `timestamptz` | yes | empty |\n\n"
        "| Key or index | Columns | Serves |\n|---|---|---|\n"
        "| primary key | `sequence` | Batch |\n| index, where `published_at is null` | `sequence` | Next |\n\n"
        "## Other\n\n| A | B | C |\n|---|---|---|\n| `x` | `y` | no |\n"
    )

    def scanner(self, root: Path) -> OutboxSection:
        """Write a README with an outbox section below a root and read it.

        Args:
            root (Path): The root folder.

        Returns:
            OutboxSection: The reader of the root.
        """
        page = root / "docs/specs/03-technical/data-model/README.md"
        page.parent.mkdir(parents=True)
        page.write_text(self.TEXT, encoding="utf-8")
        return OutboxSection(root)

    def test_the_columns_say_which_may_be_empty(self, tmp_path: Path) -> None:
        """Check that the columns of the section are read with their emptiness.

        Args:
            tmp_path (Path): The temporary folder of the test.
        """
        assert self.scanner(tmp_path).columns() == {"sequence": False, "published_at": True}

    def test_the_keys_say_what_they_are_and_their_columns(self, tmp_path: Path) -> None:
        """Check that the keys and indexes of the section are read with their kind and columns.

        Args:
            tmp_path (Path): The temporary folder of the test.
        """
        assert self.scanner(tmp_path).key_rows() == [("primary key", ["sequence"]), ("index", ["sequence"])]
