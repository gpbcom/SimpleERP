from __future__ import annotations

from typing import Type

import pytest

from erp_devops.storage.bases.exceptions import (
    SEDatabaseError,
    SEDatabaseMigrationError,
    SEDatabaseNotAnsweringError,
    SEDatabaseNotOpenError,
    SEDatabaseRefusedError,
)


class TestDatabaseErrors:
    """The tests of the exceptions of the database storage."""

    def test_the_base_is_an_exception(self) -> None:
        """Check that ``SEDatabaseError`` is an ``Exception``."""
        assert issubclass(SEDatabaseError, Exception)

    @pytest.mark.parametrize(
        "error",
        [SEDatabaseNotOpenError, SEDatabaseNotAnsweringError, SEDatabaseRefusedError, SEDatabaseMigrationError],
    )
    def test_each_error_is_a_database_error(self, error: Type[Exception]) -> None:
        """Check that each database error is a subclass of ``SEDatabaseError``.

        Args:
            error (Type[Exception]): The error class to check.
        """
        assert issubclass(error, SEDatabaseError)

    @pytest.mark.parametrize(
        "error",
        [SEDatabaseNotOpenError, SEDatabaseNotAnsweringError, SEDatabaseRefusedError, SEDatabaseMigrationError],
    )
    def test_each_error_keeps_its_message(self, error: Type[Exception]) -> None:
        """Check that each database error gives back the message it was built with.

        Args:
            error (Type[Exception]): The error class to check.
        """
        assert str(error("The reason.")) == "The reason."
