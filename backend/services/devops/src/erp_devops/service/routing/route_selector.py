from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import List, Optional

# First-party imports
from erp_devops.models.config.intake.intake_config import IntakeConfig
from erp_devops.models.intake.enums import IntakeRoute
from erp_devops.models.intake.intake_submission import IntakeSubmission
from erp_devops.models.routing.security_term_catalog import SecurityTermCatalog


class RouteSelector:
    """Choose where an accepted submission is filed (BR-F25-12, BR-F25-13).

    Attributes:
        config (IntakeConfig): The health sectors and the HDS certification of the model path.
        terms (SecurityTermCatalog): The terms of a possible vulnerability.
        logger (Logger): Logger instance.

    Notes:
        - **Health is checked first, so that no health data leaves for GitHub**, even when the report is also a
          security one.
        - **A match errs on the private side**: a term found anywhere in the text or an example, whatever its case,
          makes the report a private advisory, since a public issue cannot be taken back.
        - The text itself is never logged, only the route and the reason.
    """

    def __init__(self, config: IntakeConfig, terms: SecurityTermCatalog, logger: Optional[Logger] = None) -> None:
        """Keep the configuration and the catalogue.

        Args:
            config (IntakeConfig): The health sectors and the HDS certification of the model path.
            terms (SecurityTermCatalog): The terms of a possible vulnerability.
            logger (Optional[Logger]): Logger instance.
        """
        self.config = config
        self.terms = terms
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _is_health(self, submission: IntakeSubmission) -> bool:
        """Tell whether the company holds health data that no agent may read.

        Args:
            submission (IntakeSubmission): The submission.

        Returns:
            bool: ``True`` when a sector is a health sector and the model path is not HDS-certified.
        """
        if self.config.hds_certified_model_path:
            return False
        return any(sector in self.config.health_sectors for sector in submission.company_sectors)

    def _matched_term(self, submission: IntakeSubmission) -> bool:
        """Tell whether a security term appears in the text or an example.

        Args:
            submission (IntakeSubmission): The submission.

        Returns:
            bool: ``True`` when one term is found, whatever its case.
        """
        texts: List[str] = [submission.request.text, *submission.examples]
        lowered = [text.lower() for text in texts]
        return any(term in text for term in self.terms.terms for text in lowered)

    ############################
    # Publicly Exposed Methods #
    ############################

    def select(self, submission: IntakeSubmission) -> IntakeRoute:
        """Choose the route of one submission.

        Args:
            submission (IntakeSubmission): The submission.

        Returns:
            IntakeRoute: ``PERSON`` for health data, else ``PRIVATE_ADVISORY`` for a security report, else
                ``PUBLIC_ISSUE``.
        """
        if self._is_health(submission):
            route, reason = IntakeRoute.PERSON, "health sector"
        elif submission.security:
            route, reason = IntakeRoute.PRIVATE_ADVISORY, "reporter flag"
        elif self._matched_term(submission):
            route, reason = IntakeRoute.PRIVATE_ADVISORY, "term matched"
        else:
            route, reason = IntakeRoute.PUBLIC_ISSUE, "no health or security signal"
        self.logger.info("Route %s chosen: %s.", route.value, reason)
        return route
