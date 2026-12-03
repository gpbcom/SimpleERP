from __future__ import annotations

import pytest

from erp_devops.models.operations.exceptions.operation_errors import SEOperationNotSupportedError


class TestOperationErrors:
    def test_the_unsupported_operation_error_is_an_exception(self) -> None:
        assert issubclass(SEOperationNotSupportedError, Exception)

    def test_the_unsupported_operation_error_keeps_its_message(self) -> None:
        with pytest.raises(SEOperationNotSupportedError, match="update"):
            raise SEOperationNotSupportedError("The operation update is not supported.")
