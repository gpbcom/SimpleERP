from __future__ import annotations

from typing import ClassVar

from erp_models.exceptions.base_exceptions import SEError


class SEOperationNotSupportedError(SEError):
    """Raised when an entity is asked for an operation it does not support.

    Attributes:
        CODE (str): The code of the error pattern that the problem+json handler reads.

    Notes:
        The problem+json handler of ``erp_context`` answers it 405.
    """

    CODE: ClassVar[str] = "OPERATION-NOT-SUPPORTED-01"
