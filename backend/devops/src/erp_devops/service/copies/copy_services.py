from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Optional

# First-party imports
from erp_devops.models.config.copies.copies_config import CopiesConfig
from erp_devops.models.masking.masking_catalog import MaskingCatalog
from erp_devops.service.copies.copy_read_service import CopyReadService
from erp_devops.service.eligibility.health_data_guard import HealthDataGuard
from erp_devops.service.factories.copies.copy_refresh_job_factory import CopyRefreshJobFactory
from erp_devops.service.masking.masker import Masker
from erp_devops.storage.copy.copy_repository import CopyRepository


class CopyServices:
    """Assemble the services of the masked copies, so that the api layer never imports storage (D442, BR-F25-04).

    Attributes:
        config (CopiesConfig): Where the data, the copies, the audit and the masking catalog are.
        copies (CopyRepository): The reader of the live data, the store of the copies and the record of the reads.
        guard (HealthDataGuard): The health-data check.
        masker (Masker): The masking, with the catalog loaded once.
        reader (CopyReadService): The one read service.
        logger (Logger): Logger instance.

    Notes:
        - **The masking catalog is loaded once, when the assembly is built.**
        - The read service is the same at each call, and a refresh factory is new at each call.
    """

    def __init__(self, config: CopiesConfig, logger: Optional[Logger] = None) -> None:
        """Build the repositories, the guard, the masker and the read service.

        Args:
            config (CopiesConfig): The configuration of the copies.
            logger (Optional[Logger]): Logger instance.
        """
        self.config = config
        self.logger = logger if logger else getLogger(__name__)
        catalog = MaskingCatalog.load(config.masking_catalog_path)
        self.copies = CopyRepository(config.source_dir, config.copies_dir, config.audit_path)
        self.guard = HealthDataGuard(config.health_data_sectors, config.hds_certified_path)
        self.masker = Masker(catalog)
        self.reader = CopyReadService(self.copies, self.masker)
        self.logger.debug("Assembled the services of the masked copies.")

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def read_service(self) -> CopyReadService:
        """The read service of the copies."""
        return self.reader

    def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory:
        """Build the factory of the job that refreshes the copy of a company for a run.

        Args:
            run_id (str): The run the copy serves.
            company_id (str): The company to copy.

        Returns:
            CopyRefreshJobFactory: The factory.
        """
        self.logger.debug("Building the refresh factory of run %s.", run_id)
        return CopyRefreshJobFactory(
            run_id=run_id,
            company_id=company_id,
            copies=self.copies,
            guard=self.guard,
            masker=self.masker,
        )
