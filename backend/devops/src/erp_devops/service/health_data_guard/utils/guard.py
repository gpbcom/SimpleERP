from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import List, Optional

# First-party imports
from erp_models.records.copy.company_profile.company_profile import CompanyProfile


class HealthDataGuard:
    """Decide whether a company may have a masked copy made, so that health data stays out of reach (BR-F25-13).

    Attributes:
        health_sectors (List[str]): The sector codes that hold health data.
        hds_certified_path (bool): Whether the path that makes the copy is certified for health data hosting.
        logger (Logger): Logger instance.

    Notes:
        - **A company whose sectors are unknown is refused**, since it might hold health data.
        - A company with an empty list of sectors holds none, so it is allowed.
    """

    def __init__(self, health_sectors: List[str], hds_certified_path: bool, logger: Optional[Logger] = None) -> None:
        """Initialise the guard.

        Args:
            health_sectors (List[str]): The sector codes that hold health data.
            hds_certified_path (bool): Whether the path is certified for health data hosting.
            logger (Optional[Logger]): Logger instance.
        """
        self.health_sectors = list(health_sectors)
        self.hds_certified_path = hds_certified_path
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def allows(self, profile: CompanyProfile) -> bool:
        """Tell whether a company may be copied.

        Args:
            profile (CompanyProfile): The company's profile.

        Returns:
            bool: ``False`` when its sectors are unknown, or when it has a health sector and the path is not
                certified, ``True`` otherwise.
        """
        if profile.sectors is None:
            self.logger.warning("Company %s has unknown sectors, so it goes to a person.", profile.company_id)
            return False
        self.logger.debug("Checking the sectors of company %s.", profile.company_id)
        if any(sector in self.health_sectors for sector in profile.sectors) and not self.hds_certified_path:
            self.logger.warning("Company %s has a health sector, so it goes to a person.", profile.company_id)
            return False
        self.logger.info("Company %s may be copied.", profile.company_id)
        return True
