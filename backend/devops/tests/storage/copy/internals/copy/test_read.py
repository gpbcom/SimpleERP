from __future__ import annotations

from typing import Optional, get_type_hints

from erp_devops.storage.copy.internals.copy.read import CopyReadOptions
from erp_devops.storage.copy.internals.enums import CopyRecord
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.enums import CopyTool


class TestCopyReadOptions:
    """The tests of the options of ``CopyRepository.read``."""

    def test_the_options_are_not_total(self) -> None:
        """Check that no option is required."""
        assert CopyReadOptions.__total__ is False
        assert CopyReadOptions.__required_keys__ == frozenset()

    def test_the_keys_and_their_types(self) -> None:
        """Check that the options are ``record``, ``run_id``, ``tool`` and ``page`` with their types."""
        assert get_type_hints(CopyReadOptions) == {
            "record": CopyRecord,
            "run_id": RecordId,
            "tool": CopyTool,
            "page": Optional[str],
        }
