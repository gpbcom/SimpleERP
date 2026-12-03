from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Optional

# First-party imports
from erp_devops.lifecycle.factories.runnable_factory import RunnableFactory
from erp_devops.service.health_data_guard.health_data_guard import HealthDataGuard
from erp_devops.service.jobs.copy_refresh_job import CopyRefreshJob
from erp_devops.service.masker.masker import Masker
from erp_devops.storage.company_source.company_source import CompanySourceRepository
from erp_devops.storage.copy.copy import CopyRepository


class CopyRefreshJobFactory(RunnableFactory[CopyRefreshJob]):
    """Build the job that refreshes the masked copy of one company for one run.

    Attributes:
        run_id (str): The run the copy serves.
        company_id (str): The company to copy.
        copies (CopyRepository): Where the copy is saved.
        sources (CompanySourceRepository): Where the live data is read.
        guard (HealthDataGuard): The health-data check.
        masker (Masker): The masking of the snapshot.
        logger (Logger): Logger instance.

    Notes:
        **It is the only place that calls the constructor of ``CopyRefreshJob``.**
    """

    def __init__(
        self,
        run_id: str,
        company_id: str,
        copies: CopyRepository,
        sources: CompanySourceRepository,
        guard: HealthDataGuard,
        masker: Masker,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the factory.

        Args:
            run_id (str): The run the copy serves.
            company_id (str): The company to copy.
            copies (CopyRepository): Where the copy is saved.
            sources (CompanySourceRepository): Where the live data is read.
            guard (HealthDataGuard): The health-data check.
            masker (Masker): The masking of the snapshot.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)
        self.run_id = run_id
        self.company_id = company_id
        self.copies = copies
        self.sources = sources
        self.guard = guard
        self.masker = masker

    ############################
    # Publicly Exposed Methods #
    ############################

    def create(self) -> CopyRefreshJob:
        """Build a new refresh job, not yet initialised.

        Returns:
            CopyRefreshJob: The job.
        """
        self.logger.debug("Creating the refresh job of run %s.", self.run_id)
        return CopyRefreshJob(
            run_id=self.run_id,
            company_id=self.company_id,
            copies=self.copies,
            sources=self.sources,
            guard=self.guard,
            masker=self.masker,
        )
