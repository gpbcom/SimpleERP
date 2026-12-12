from __future__ import annotations

from typing import Dict, get_type_hints

from erp_devops.storage.platform.internals.audit.read import AuditReadOptions
from erp_devops.storage.platform.internals.enums import AuditRecord
from erp_models.schema.requests.platform.audit.query import AuditQuery


class TestAuditReadOptions:
    """The tests of the typed options of ``AuditRepository.read``."""

    def test_the_options_are_total_false(self) -> None:
        """Check that no key of the options is required."""
        assert AuditReadOptions.__total__ is False
        assert AuditReadOptions.__required_keys__ == frozenset()

    def test_the_keys_are_record_and_query(self) -> None:
        """Check that the options hold the keys ``record`` and ``query``."""
        assert AuditReadOptions.__optional_keys__ == frozenset({"record", "query"})

    def test_the_keys_are_typed_by_the_enum_and_the_query(self) -> None:
        """Check that ``record`` is an ``AuditRecord`` and ``query`` an ``AuditQuery``."""
        hints: Dict[str, type] = get_type_hints(AuditReadOptions)

        assert hints == {"record": AuditRecord, "query": AuditQuery}

    def test_the_options_can_be_built_empty_or_full(self) -> None:
        """Check that the options are built with no key, or with both."""
        query = AuditQuery()

        assert AuditReadOptions() == {}
        assert AuditReadOptions(record=AuditRecord.COUNT, query=query) == {"record": AuditRecord.COUNT, "query": query}
