from __future__ import annotations


class SEOperationError(Exception):
    """Base class for every error raised while an entity runs an operation.

    Notes:
        This is devops's own copy, written apart from ``erp_models``, because the closed service may not link or copy
        AGPL code (D388).
    """


class SEOperationNotSupportedError(SEOperationError):
    """Raised when an entity does not support the operation asked for, answered with a 405.

    Notes:
        This is devops's own copy, written apart from ``erp_models``, because the closed service may not link or copy
        AGPL code (D388).
    """
