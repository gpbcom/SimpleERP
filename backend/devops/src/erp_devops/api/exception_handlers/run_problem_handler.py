from __future__ import annotations

# Standard library imports
import re
from typing import ClassVar, Dict, List, Tuple

# Third-party imports
from pydantic import ValidationError

# First-party imports
from erp_devops.api.exception_handlers.operation_problem_handler import OperationProblemHandler
from erp_devops.api.exception_handlers.problem_handler import ProblemHandler
from erp_devops.models.devops_agent_reads.exceptions.devops_agent_read_exceptions import (
    SEInvalidDevopsAgentReadException,
)
from erp_devops.models.devops_agent_runs.exceptions.devops_agent_run_exceptions import SEInvalidDevopsAgentRunException
from erp_devops.models.devops_agent_writes.exceptions.devops_agent_write_exceptions import (
    SEInvalidDevopsAgentWriteException,
)
from erp_devops.models.reads.exceptions.read_request_exceptions import SEInvalidReadRequestException
from erp_devops.models.refresh.exceptions.refresh_request_exceptions import SEInvalidRefreshRequestException
from erp_devops.service.copy.exceptions.copy_errors import (
    SECopyNotFoundError,
    SECopyReadRefusedError,
    SECopyRefreshFailedError,
    SECopyRunBoundToAnotherCompanyError,
)
from erp_devops.service.devops_agent_run.exceptions.devops_agent_run_errors import SEDevopsAgentRunDuplicateError


class RunProblemHandler(OperationProblemHandler):
    """Answer the errors of the agent run routes and of the copy routes in problem+json (D122, BR-F25-11).

    Attributes:
        FIELD_PATTERN (ClassVar[str]): Reads the field out of the name of a model exception.
        FIELD_ERRORS (ClassVar[Tuple[type, ...]]): The model exceptions whose class name names the field at fault.
        ANSWERS (ClassVar[Dict[type, Tuple[str, int]]]): The code and the status of each error of the service, the
            operations' and the 409 of a run recorded twice, the 404, 409 and 502 of a copy.
        FIELDS (ClassVar[Dict[type, List[str]]]): The fields at fault that the answer of a conflict names.
        INVALID_REQUESTS (ClassVar[Tuple[type, ...]]): The errors of an invalid request, the operations' and those of
            a run, a read and a refresh, whose answer names the fields at fault.

    Notes:
        - **The catalogue holds no code of its own for the runs and the copies yet**: they use ``DEVOPS-REQUEST-01``
          with 404, 409 and 422, and ``DEVOPS-INTAKE-02`` with 502 for a copy that could not be refreshed.
        - **No message of an exception reaches a body or a log**: a body names the fields at fault and never a value.
        - A model exception names its field in its class name, as in ``SEDevopsAgentRunInvalidCostUsd``.
    """

    FIELD_PATTERN: ClassVar[str] = r"^SE[A-Za-z]*?Invalid([A-Za-z]+)$"
    FIELD_ERRORS: ClassVar[Tuple[type, ...]] = (
        SEInvalidDevopsAgentRunException,
        SEInvalidDevopsAgentReadException,
        SEInvalidDevopsAgentWriteException,
        SEInvalidReadRequestException,
        SEInvalidRefreshRequestException,
    )
    ANSWERS: ClassVar[Dict[type, Tuple[str, int]]] = {
        **OperationProblemHandler.ANSWERS,
        SEDevopsAgentRunDuplicateError: (ProblemHandler.REQUEST_CODE, 409),
        SECopyNotFoundError: (ProblemHandler.REQUEST_CODE, 404),
        SECopyReadRefusedError: (ProblemHandler.REQUEST_CODE, 409),
        SECopyRunBoundToAnotherCompanyError: (ProblemHandler.REQUEST_CODE, 409),
        SECopyRefreshFailedError: ("DEVOPS-INTAKE-02", 502),
    }
    FIELDS: ClassVar[Dict[type, List[str]]] = {
        SEDevopsAgentRunDuplicateError: ["run_id"],
        SECopyRunBoundToAnotherCompanyError: ["company_id"],
    }
    INVALID_REQUESTS: ClassVar[Tuple[type, ...]] = (
        *OperationProblemHandler.INVALID_REQUESTS,
        ValidationError,
        *FIELD_ERRORS,
    )

    ############################
    # Internal Helpers Methods #
    ############################

    def _snake(self, name: str) -> str:
        """Turn a title-case name into snake case.

        Args:
            name (str): The name, such as ``CostUsd``.

        Returns:
            str: The snake case name, such as ``cost_usd``.
        """
        return re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()

    def _fields_of(self, error: Exception) -> List[str]:
        """Name the fields a validation failure of a run, a read or a refresh is about.

        Args:
            error (Exception): A model exception or a Pydantic ``ValidationError``.

        Returns:
            List[str]: The names of the fields, sorted, with no value, and none for another error.
        """
        if isinstance(error, ValidationError):
            names = {str(item["loc"][0]) for item in error.errors() if item["loc"]}
            self.logger.debug("Named %d fields of a validation error.", len(names))
            return sorted(names)
        found = re.match(self.FIELD_PATTERN, type(error).__name__)
        if found and isinstance(error, self.FIELD_ERRORS):
            self.logger.debug("Named the field of %s.", type(error).__name__)
            return [self._snake(found.group(1))]
        self.logger.debug("Named no field for %s.", type(error).__name__)
        return []
