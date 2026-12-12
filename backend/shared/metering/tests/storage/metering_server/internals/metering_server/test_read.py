from __future__ import annotations

from typing import Dict, get_type_hints

from erp_metering.storage.metering_server.internals.metering_server.read import MeteringServerReadOptions
from erp_models.schema.metering.paid_call import PaidCall


class TestMeteringServerReadOptions:
    """The tests of the typed options of ``MeteringServerRepository.read``."""

    def test_the_options_are_total_false(self) -> None:
        """Check that no key of the options is required."""
        assert MeteringServerReadOptions.__total__ is False
        assert MeteringServerReadOptions.__required_keys__ == frozenset()

    def test_the_only_key_is_paid_call(self) -> None:
        """Check that the options hold the one key ``paid_call``."""
        assert MeteringServerReadOptions.__optional_keys__ == frozenset({"paid_call"})

    def test_the_paid_call_is_typed_by_the_paid_call_model(self) -> None:
        """Check that ``paid_call`` is a ``PaidCall``."""
        hints: Dict[str, type] = get_type_hints(MeteringServerReadOptions)

        assert hints == {"paid_call": PaidCall}
