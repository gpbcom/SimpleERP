from __future__ import annotations

# Standard library imports
from typing import ClassVar, Dict, Tuple

# First-party imports
from erp_devops.api.exception_handlers.problem_handler import ProblemHandler
from erp_devops.models.page_filters.exceptions.page_filter_exceptions import SEInvalidPageFilterException
from erp_devops.service.read.exceptions.read_errors import (
    SEReadInvalidCursorError,
    SEReadInvalidLimitError,
    SEReadInvalidViewError,
    SEReadNotFoundError,
    SEReadSourceNotAnsweringError,
    SEReadSourceRefusedError,
)


class ReadProblemHandler(ProblemHandler):
    """Answer the errors of the read API in problem+json, with the codes of the catalogue (D122).

    Attributes:
        ANSWERS (ClassVar[Dict[type, Tuple[str, int]]]): The code and the status of each error of the service,
            the intake's and the reads'.
        INVALID_REQUESTS (ClassVar[Tuple[type, ...]]): The errors of an invalid request, the intake's and those of
            the query parameters of the lists.

    Notes:
        - **The catalogue holds no code of its own for the reads yet**: a bad parameter and an unknown id use
          ``DEVOPS-REQUEST-01`` with the status 422 and 404, and a GitHub that does not answer or refuses uses the
          codes of the intake, ``DEVOPS-INTAKE-01`` with 503 and ``DEVOPS-INTAKE-02`` with 502.
        - No message of an exception reaches a body or a log, as in ``ProblemHandler``.
    """

    ANSWERS: ClassVar[Dict[type, Tuple[str, int]]] = {
        **ProblemHandler.ANSWERS,
        SEReadInvalidViewError: (ProblemHandler.REQUEST_CODE, 422),
        SEReadInvalidCursorError: (ProblemHandler.REQUEST_CODE, 422),
        SEReadInvalidLimitError: (ProblemHandler.REQUEST_CODE, 422),
        SEReadNotFoundError: (ProblemHandler.REQUEST_CODE, 404),
        SEReadSourceNotAnsweringError: ("DEVOPS-INTAKE-01", 503),
        SEReadSourceRefusedError: ("DEVOPS-INTAKE-02", 502),
    }
    INVALID_REQUESTS: ClassVar[Tuple[type, ...]] = (*ProblemHandler.INVALID_REQUESTS, SEInvalidPageFilterException)
