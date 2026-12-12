from __future__ import annotations

from typing import get_type_hints

from erp_devops.storage.copy.internals.copy.list import CopyListOptions
from erp_devops.storage.copy.internals.enums import CopyRecord
from erp_models.ids.record_id import RecordId


class TestCopyListOptions:
    """The tests of the options of ``CopyRepository.list``."""

    def test_the_options_are_not_total(self) -> None:
        """Check that no option is required."""
        assert CopyListOptions.__total__ is False
        assert CopyListOptions.__required_keys__ == frozenset()

    def test_the_keys_and_their_types(self) -> None:
        """Check that the options are ``record`` and ``run_id`` with their types."""
        assert get_type_hints(CopyListOptions) == {"record": CopyRecord, "run_id": RecordId}
