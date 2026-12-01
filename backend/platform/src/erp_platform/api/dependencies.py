from __future__ import annotations

# Standard library imports
from logging import Logger

# Third-party imports
from fastapi import Request

# First-party imports
from erp_platform.service.contract.contract_service import ContractService
from erp_platform.service.health.health_service import HealthService
from erp_platform.service.problem.problem_service import ProblemService


def get_logger(request: Request) -> Logger:
    """Return the logger of the service.

    Args:
        request (Request): The request being answered.

    Returns:
        Logger: The logger the application factory was given.
    """
    logger: Logger = request.app.state.logger
    return logger


def get_contract_service(request: Request) -> ContractService:
    """Return the service that checks the OpenAPI contract.

    Args:
        request (Request): The request being answered.

    Returns:
        ContractService: The contract service of the application.
    """
    service: ContractService = request.app.state.contract_service
    return service


def get_health_service(request: Request) -> HealthService:
    """Return the service that answers the health check.

    Args:
        request (Request): The request being answered.

    Returns:
        HealthService: The health service of the application.
    """
    service: HealthService = request.app.state.health_service
    return service


def get_problem_service(request: Request) -> ProblemService:
    """Return the service that builds the problem bodies.

    Args:
        request (Request): The request being answered.

    Returns:
        ProblemService: The problem service of the application.
    """
    service: ProblemService = request.app.state.problem_service
    return service
