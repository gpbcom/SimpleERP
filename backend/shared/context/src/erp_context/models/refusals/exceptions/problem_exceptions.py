from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidProblemException(SEInvalidModelException):
    """Exception raised when an invalid Problem is provided.

    Notes:
        It does not subclass ``ValueError``, so that Pydantic does not wrap it in a ``ValidationError``.
    """


class SEProblemInvalidAction(SEInvalidProblemException):
    """Exception raised when an invalid ``action`` is provided."""


class SEProblemInvalidCode(SEInvalidProblemException):
    """Exception raised when an invalid ``code`` is provided."""


class SEProblemInvalidDetail(SEInvalidProblemException):
    """Exception raised when an invalid ``detail`` is provided."""


class SEProblemInvalidInstance(SEInvalidProblemException):
    """Exception raised when an invalid ``instance`` is provided."""


class SEProblemInvalidReference(SEInvalidProblemException):
    """Exception raised when an invalid ``reference`` is provided."""


class SEProblemInvalidStatus(SEInvalidProblemException):
    """Exception raised when an invalid ``status`` is provided."""


class SEProblemInvalidTitle(SEInvalidProblemException):
    """Exception raised when an invalid ``title`` is provided."""


class SEProblemInvalidType(SEInvalidProblemException):
    """Exception raised when an invalid ``type`` is provided."""
