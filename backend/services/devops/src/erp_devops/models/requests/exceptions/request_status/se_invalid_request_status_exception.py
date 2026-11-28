from __future__ import annotations


class SEInvalidRequestStatusException(Exception):
    """Exception raised when an invalid RequestStatus is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """
