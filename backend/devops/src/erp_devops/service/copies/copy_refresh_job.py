from __future__ import annotations

# Standard library imports
from datetime import UTC, datetime
from logging import Logger
from typing import ClassVar, Optional

# First-party imports
from erp_devops.lifecycle.runnables.async_runnable import AsyncRunnable
from erp_devops.models.copies.enums import CopyState
from erp_devops.models.copies.masked_copy import MaskedCopy
from erp_devops.service.copies.exceptions import SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError
from erp_devops.service.eligibility.health_data_guard import HealthDataGuard
from erp_devops.service.masking.masker import Masker
from erp_devops.storage.copy.copy_repository import CopyRepository
from erp_devops.storage.copy.exceptions import SECompanySourceNotFoundError, SECopyStorageUnreadableError


class CopyRefreshJob(AsyncRunnable):
    """Refresh the masked copy of one company for one run (D442, BR-F25-04, BR-F25-13, UC-F25-08).

    Attributes:
        UNKNOWN_COUNTRY (str): The country written on a failed record, since the company's own is not known.
        run_id (str): The run the copy serves.
        company_id (str): The company to copy.
        copies (CopyRepository): Where the company's live data is read, never written, and the copy is saved.
        guard (HealthDataGuard): The check that keeps health data out of reach.
        masker (Masker): The masking of the snapshot.
        state (CopyState): Where the refresh stands, read after ``execute``.
        copy (Optional[MaskedCopy]): The record saved, read after ``execute``.
        logger (Logger): Logger instance.

    Notes:
        - The order is the profile, the health-data check, then either a held record or snapshot, mask and save.
        - **A company out of reach is held for a person, and its snapshot is never read.**
        - A missing or unreadable source saves a ``failed`` record, then raises ``SECopyRefreshFailedError``.
        - **A run stays bound to the company of its first copy** (BR-F25-04, D442): a refresh that names another
          company raises ``SECopyRunBoundToAnotherCompanyError`` and saves nothing, so the old copy stays.
        - **No value of the company is ever logged**, only the run and company ids.
    """

    UNKNOWN_COUNTRY: ClassVar[str] = "XX"

    def __init__(
        self,
        run_id: str,
        company_id: str,
        copies: CopyRepository,
        guard: HealthDataGuard,
        masker: Masker,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the job.

        Args:
            run_id (str): The run the copy serves.
            company_id (str): The company to copy.
            copies (CopyRepository): Where the live data is read and the copy is saved.
            guard (HealthDataGuard): The health-data check.
            masker (Masker): The masking of the snapshot.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)
        self.run_id = run_id
        self.company_id = company_id
        self.copies = copies
        self.guard = guard
        self.masker = masker
        self.state = CopyState.REFRESHING
        self.copy: Optional[MaskedCopy] = None

    ############################
    # Internal Helpers Methods #
    ############################

    async def record(self, state: CopyState, country: str) -> MaskedCopy:
        """Save a record without content, held or failed.

        Args:
            state (CopyState): ``HELD_FOR_PERSON`` or ``FAILED``.
            country (str): The company's country, or ``UNKNOWN_COUNTRY``.

        Returns:
            MaskedCopy: The record saved.
        """
        record = MaskedCopy(
            run_id=self.run_id,
            company_id=self.company_id,
            country=country,
            state=state,
            refreshed_at=datetime.now(UTC),
        )
        await self.copies.create(record)
        self.logger.info("Saved a %s record of company %s for run %s.", state.value, self.company_id, self.run_id)
        return record

    ############################
    # Publicly Exposed Methods #
    ############################

    async def initialize(self) -> None:
        """Start from the refreshing state, with no record."""
        self.state = CopyState.REFRESHING
        self.copy = None
        self.logger.debug("Refreshing the copy of company %s for run %s.", self.company_id, self.run_id)

    async def run(self) -> None:
        """Refresh the copy: hold it for a person when out of reach, otherwise snapshot, mask and save.

        Raises:
            SECopyRunBoundToAnotherCompanyError: When the run already has a copy of another company.
            SECopyRefreshFailedError: When the company's data cannot be found or read.
        """
        existing = await self.copies.read(self.run_id)
        if existing is not None and existing.company_id != self.company_id:
            self.state = CopyState.FAILED
            self.logger.warning(
                "Refused to move run %s from company %s to company %s.",
                self.run_id,
                existing.company_id,
                self.company_id,
            )
            raise SECopyRunBoundToAnotherCompanyError(
                f"Run {self.run_id!r} is already bound to another company. "  # noqa: E501
                "Its copy is kept."
            )
        try:
            profile = self.copies.profile(self.company_id)
            if not self.guard.allows(profile):
                self.copy = await self.record(CopyState.HELD_FOR_PERSON, profile.country)
                self.state = CopyState.HELD_FOR_PERSON
                self.logger.warning("Company %s is held for a person, run %s.", self.company_id, self.run_id)
                return
            snapshot = self.copies.snapshot(self.company_id)
            masked = self.masker.mask(snapshot, self.run_id, datetime.now(UTC))
            await self.copies.create(masked)
        except (SECompanySourceNotFoundError, SECopyStorageUnreadableError) as error:
            self.copy = await self.record(CopyState.FAILED, self.UNKNOWN_COUNTRY)
            self.state = CopyState.FAILED
            self.logger.error(
                "Failed to refresh the copy of company %s for run %s with %s.",
                self.company_id,
                self.run_id,
                type(error).__name__,
            )
            raise SECopyRefreshFailedError(
                f"Failed to refresh the copy of company {self.company_id!r} for run {self.run_id!r}. "  # noqa: E501
                f"The source failed with {type(error).__name__}."
            ) from error
        self.copy = masked
        self.state = CopyState.READY
        self.logger.info("Refreshed the copy of company %s for run %s.", self.company_id, self.run_id)

    async def close(self) -> None:
        """Release nothing, since the job holds no resource."""
        self.logger.debug("Closed the refresh of run %s.", self.run_id)
