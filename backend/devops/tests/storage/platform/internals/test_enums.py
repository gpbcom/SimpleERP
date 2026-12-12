from __future__ import annotations

from enum import StrEnum

import pytest

from erp_devops.storage.platform.internals import enums
from erp_devops.storage.platform.internals.enums import AuditRecord


class TestEnums:
    """The tests of the enums of the platform storage internals."""

    def test_the_enums_live_in_a_file_named_enums_py(self) -> None:
        """Check that the enums of the folder are in ``enums.py``."""
        assert enums.__name__.rsplit(".", 1)[-1] == "enums"

    def test_audit_record_is_a_string_enum(self) -> None:
        """Check that ``AuditRecord`` is a ``StrEnum``."""
        assert issubclass(AuditRecord, StrEnum)

    def test_audit_record_has_the_count_member_only(self) -> None:
        """Check that the only member of ``AuditRecord`` is ``COUNT``."""
        assert [member.name for member in AuditRecord] == ["COUNT"]

    def test_the_count_value_is_in_kebab_case(self) -> None:
        """Check that ``COUNT`` has the value ``count`` and round-trips."""
        assert AuditRecord.COUNT.value == "count"
        assert AuditRecord("count") is AuditRecord.COUNT

    def test_the_values_are_unique(self) -> None:
        """Check that no two members share a value."""
        values = [member.value for member in AuditRecord]

        assert len(values) == len(set(values))

    def test_an_unknown_value_is_refused(self) -> None:
        """Check that an unknown value is refused with a ``ValueError``."""
        with pytest.raises(ValueError, match="not a valid AuditRecord"):
            AuditRecord("unknown")
