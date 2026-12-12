from __future__ import annotations

from erp_devops.storage.copy.internals.enums import CopyRecord


class TestEnums:
    """The tests of the enums of the copy storage."""

    def test_copy_record_values(self) -> None:
        """Check that ``CopyRecord`` has the kebab-case values of the kinds of record."""
        assert {member.name: member.value for member in CopyRecord} == {"PART": "part", "READ": "read"}
