from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Optional

# Third-party imports
from fastapi import APIRouter

# First-party imports
from erp_devops.models.intake.intake_receipt import IntakeReceipt
from erp_devops.models.intake.intake_submission import IntakeSubmission
from erp_devops.service.intake.intake_service import IntakeService


class IntakeRouter:
    """The intake route of the service (UC-F25-01, UC-F25-02, UC-F25-03).

    Attributes:
        service (IntakeService): Files the submissions.
        logger (Logger): Logger instance.
        router (APIRouter): The router, with ``POST /intake/requests``.

    Notes:
        - The router holds no business rule: the failures are raised by the service and answered by the problem
          handler.
    """

    def __init__(self, service: IntakeService, logger: Optional[Logger] = None) -> None:
        """Initialise the router.

        Args:
            service (IntakeService): Files the submissions.
            logger (Optional[Logger]): Logger instance.
        """
        self.service = service
        self.logger = logger if logger else getLogger(__name__)
        self.router = APIRouter()
        self.router.add_api_route(
            "/intake/requests",
            self.submit,
            methods=["POST"],
            response_model=IntakeReceipt,
            status_code=201,
        )

    ############################
    # Publicly Exposed Methods #
    ############################

    async def submit(self, submission: IntakeSubmission) -> IntakeReceipt:
        """Answer ``POST /intake/requests``.

        Args:
            submission (IntakeSubmission): The bug or feature request of the customer.

        Returns:
            IntakeReceipt: The reference and the received status.
        """
        self.logger.info("Received the intake request %s.", submission.submission_id)
        return await self.service.submit(submission)
