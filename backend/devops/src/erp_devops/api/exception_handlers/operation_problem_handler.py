from __future__ import annotations

# Standard library imports
from typing import ClassVar, Dict, Tuple

# First-party imports
from erp_devops.api.exception_handlers.problem_handler import ProblemHandler
from erp_devops.api.exception_handlers.read_problem_handler import ReadProblemHandler
from erp_devops.models.operations.exceptions.operation_errors import SEOperationNotSupportedError
from erp_devops.models.request_budgets.exceptions.request_budget_exceptions import SEInvalidRequestBudgetException
from erp_devops.service.budget.exceptions.budget_errors import SEBudgetRequestUnknownError
from erp_devops.service.cost.exceptions.cost_errors import SECostRequestUnknownError
from erp_devops.service.quality.exceptions import SEQualityInvalidPeriodError


class OperationProblemHandler(ReadProblemHandler):
    """Answer the errors of the read API and an unsupported operation in problem+json (D122, D576).

    Attributes:
        ANSWERS (ClassVar[Dict[type, Tuple[str, int]]]): The code and the status of each error of the service, the
            reads', the 405 of an operation an entity does not support and the 422 of a bad request, period or budget.
        INVALID_REQUESTS (ClassVar[Tuple[type, ...]]): The errors of an invalid request, the reads' and a bad budget.

    Notes:
        - An ``SEOperationNotSupportedError`` is answered 405 with ``DEVOPS-REQUEST-01``, because the catalogue holds
          no code of its own for it yet.
        - No message of an exception reaches a body or a log, as in ``ProblemHandler``.
    """

    ANSWERS: ClassVar[Dict[type, Tuple[str, int]]] = {
        **ReadProblemHandler.ANSWERS,
        SEOperationNotSupportedError: (ProblemHandler.REQUEST_CODE, 405),
        SEBudgetRequestUnknownError: (ProblemHandler.REQUEST_CODE, 422),
        SECostRequestUnknownError: (ProblemHandler.REQUEST_CODE, 422),
        SEQualityInvalidPeriodError: (ProblemHandler.REQUEST_CODE, 422),
    }
    INVALID_REQUESTS: ClassVar[Tuple[type, ...]] = (
        *ReadProblemHandler.INVALID_REQUESTS,
        SEInvalidRequestBudgetException,
    )
