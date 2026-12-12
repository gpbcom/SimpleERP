from __future__ import annotations

import pytest

from common_storage_lib.adapters.base import exceptions
from common_storage_lib.adapters.base.exceptions import SEAdapterError, SEAdapterRowsError, SEAdapterValueError


class TestAdapterErrors:
    """Tests of the adapter error family."""

    def test_the_base_is_an_exception(self) -> None:
        """Check that ``SEAdapterError`` subclasses ``Exception``."""
        assert issubclass(SEAdapterError, Exception)

    @pytest.mark.parametrize("error", [SEAdapterRowsError, SEAdapterValueError])
    def test_each_error_is_an_adapter_error(self, error: type[SEAdapterError]) -> None:
        """Check that each error of the family subclasses the base.

        Args:
            error (type[SEAdapterError]): One error class.
        """
        assert issubclass(error, SEAdapterError)

    def test_the_two_errors_are_distinct(self) -> None:
        """Check that a rows error is not a value error."""
        assert not issubclass(SEAdapterRowsError, SEAdapterValueError)
        assert not issubclass(SEAdapterValueError, SEAdapterRowsError)

    def test_the_package_exports_the_family_in_a_sorted_list(self) -> None:
        """Check that ``__all__`` lists the three errors, sorted."""
        assert exceptions.__all__ == ["SEAdapterError", "SEAdapterRowsError", "SEAdapterValueError"]
