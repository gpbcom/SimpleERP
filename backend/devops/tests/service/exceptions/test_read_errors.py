from __future__ import annotations

from typing import Type

import pytest

from erp_devops.service.exceptions import (
    SEReadError,
    SEReadInvalidCursorError,
    SEReadInvalidLimitError,
    SEReadInvalidViewError,
    SEReadNotFoundError,
    SEReadNoViewError,
    SEReadSourceNotAnsweringError,
    SEReadSourceRefusedError,
)


class TestReadErrors:
    def test_the_base_is_an_exception(self) -> None:
        assert issubclass(SEReadError, Exception)

    @pytest.mark.parametrize(
        "error",
        [
            SEReadInvalidCursorError,
            SEReadInvalidLimitError,
            SEReadInvalidViewError,
            SEReadNoViewError,
            SEReadNotFoundError,
            SEReadSourceNotAnsweringError,
            SEReadSourceRefusedError,
        ],
    )
    def test_every_read_error_subclasses_the_base(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEReadError)

    def test_a_specific_error_is_caught_as_the_base(self) -> None:
        with pytest.raises(SEReadError):
            raise SEReadNotFoundError("No such issue.")
