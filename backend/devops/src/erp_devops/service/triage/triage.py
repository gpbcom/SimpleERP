from __future__ import annotations

# Standard library imports
from datetime import UTC, datetime, timedelta
from logging import Logger, getLogger
from typing import Callable, Dict, List, Optional

# First-party imports
from erp_devops.entities.services.base import BaseService
from erp_devops.models.list_pages.list_page import ListPage
from erp_devops.models.no_payloads.no_payload import NoPayload
from erp_devops.models.reach.reach import Reach
from erp_devops.models.triage.enums import Severity, TriageStage, TriageState
from erp_devops.models.triage.triage import Triage
from erp_devops.models.triage.triage_creation import TriageCreation
from erp_devops.models.triage.triage_time_left import TriageTimeLeft
from erp_devops.models.triage_targets.triage_target import TriageTarget
from erp_devops.models.triage_targets_configs.triage_targets_config import TriageTargetsConfig
from erp_devops.service.triage.exceptions import SETriageTransitionError


class TriageService(BaseService[Triage, int, TriageCreation, NoPayload, NoPayload]):
    """Everything the application does with the triage of a request.

    Attributes:
        targets (TriageTargetsConfig): The target times of each severity.
        clock (Optional[Callable[[], datetime]]): Returns the current timezone-aware time, or ``None`` for the system.
        logger (Logger): Logger instance.

    Notes:
        - A triage is the maintainer's confirmed triage, the agents only propose (BR-F25-07, BR-F25-14).
        - A target is in whole hours from the moment of the triage (BR-F25-14, E-F25-11).
        - A triage is late when the clock is strictly after a target that still applies, and late stays late.
        - Named commands: ``rank``, ``check``, ``flag_late``, ``acknowledge`` and ``resolve``.
        - Only ``create`` is an operation of the five: ``get``, ``update``, ``delete`` and ``list`` are not supported.
        - The ranking is lexicographic on companies, users and votes, the lowest ticket number breaking a tie.
        - **A triage is never changed**: each step returns a new one that the model validates again.
    """

    def __init__(
        self,
        targets: TriageTargetsConfig,
        clock: Optional[Callable[[], datetime]] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the service.

        Args:
            targets (TriageTargetsConfig): The target times of each severity.
            clock (Optional[Callable[[], datetime]]): Returns the current time, or ``None`` for the system clock.
            logger (Optional[Logger]): Logger instance.
        """
        self.targets = targets
        self.clock = clock
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _now(self) -> datetime:
        """Return the current time.

        Returns:
            datetime: The time of the given clock, or the system time in UTC without one.
        """
        if self.clock is not None:
            self.logger.debug("Reading the time from the given clock.")
            return self.clock()
        self.logger.debug("Reading the system time.")
        return datetime.now(UTC)

    def _updated(self, triage: Triage, stage: TriageStage, state: TriageState) -> Triage:
        """Build a new triage from another with a new stage and state, and its time left counted again.

        Args:
            triage (Triage): The triage to start from.
            stage (TriageStage): The new stage.
            state (TriageState): The new state.

        Returns:
            Triage: The new triage, validated again by the model.
        """
        data = triage.model_dump()
        data["stage"] = stage
        data["state"] = state
        moved = Triage.model_validate(data)
        data["time_left"] = self._time_left(moved)
        self.logger.debug("Updated one triage to the stage %s and the state %s.", stage, state)
        return Triage.model_validate(data)

    def _seconds_left(self, target: Optional[datetime], now: datetime) -> Optional[int]:
        """Count the seconds from now to a target.

        Args:
            target (Optional[datetime]): The target time, or ``None`` for no target.
            now (datetime): The current time.

        Returns:
            Optional[int]: The seconds left, negative once passed, or ``None`` for no target.
        """
        if target is None:
            self.logger.debug("No target to count the seconds to.")
            return None
        return int((target - now).total_seconds())

    def _target_for(self, severity: Severity) -> TriageTarget:
        """Return the target times of a severity.

        Args:
            severity (Severity): The severity of the request.

        Returns:
            TriageTarget: The configured target.
        """
        match severity:
            case Severity.CRITICAL:
                return self.targets.critical
            case Severity.HIGH:
                return self.targets.high
            case Severity.NORMAL:
                return self.targets.normal
            case Severity.LOW:
                return self.targets.low

    def _time_left(self, triage: Triage) -> TriageTimeLeft:
        """Count the time left before each target of a triage.

        Args:
            triage (Triage): The triage.

        Returns:
            TriageTimeLeft: The seconds left, ``None`` where no target applies.
        """
        now = self._now()
        self.logger.debug("Counting the time left of a triage in the stage %s.", triage.stage)
        match triage.stage:
            case TriageStage.TRIAGED:
                return TriageTimeLeft(
                    acknowledge_left_s=self._seconds_left(triage.acknowledge_by, now),
                    resolve_left_s=self._seconds_left(triage.resolve_by, now),
                )
            case TriageStage.ACKNOWLEDGED:
                return TriageTimeLeft(resolve_left_s=self._seconds_left(triage.resolve_by, now))
            case TriageStage.RESOLVED:
                return TriageTimeLeft()

    ############################
    # Publicly Exposed Methods #
    ############################

    def rank(self, reaches: Dict[int, Reach]) -> Dict[int, int]:
        """Rank tickets from the widest reach to the narrowest.

        Args:
            reaches (Dict[int, Reach]): The reach of each ticket, by ticket number.

        Returns:
            Dict[int, int]: The priority of each ticket, from 1 to the number of tickets, in rank order.
        """
        self.logger.debug("Ranking %d tickets.", len(reaches))
        ordered: List[int] = sorted(
            reaches,
            key=lambda number: (-reaches[number].companies, -reaches[number].users, -reaches[number].votes, number),
        )
        ranks = {number: position for position, number in enumerate(ordered, start=1)}
        self.logger.info("Ranked %d tickets.", len(ranks))
        return ranks

    def check(self, triage: Triage) -> Triage:
        """Mark a triage late when a target that still applies has passed, and count its time left.

        Args:
            triage (Triage): The triage.

        Returns:
            Triage: The triage with its time left, late or not. A resolved one is returned as it is.
        """
        if triage.stage == TriageStage.RESOLVED:
            self.logger.debug("Ticket %d is resolved, so it needs no check.", triage.ticket)
            return triage
        if triage.state == TriageState.LATE:
            self.logger.debug("Ticket %d is already late.", triage.ticket)
            return self._updated(triage, triage.stage, triage.state)
        left = self._time_left(triage)
        passed = [value for value in (left.acknowledge_left_s, left.resolve_left_s) if value is not None and value < 0]
        if not passed:
            self.logger.debug("Ticket %d is within its targets.", triage.ticket)
            return self._updated(triage, triage.stage, triage.state)
        self.logger.debug("Ticket %d has passed a target.", triage.ticket)
        return self._updated(triage, triage.stage, TriageState.LATE)

    def flag_late(self, triages: List[Triage]) -> List[Triage]:
        """Pick the late triages, to flag them to the maintainers.

        Args:
            triages (List[Triage]): The triages to check.

        Returns:
            List[Triage]: The late triages, marked late, in the order given.
        """
        flagged: List[Triage] = []
        for triage in triages:
            checked = self.check(triage)
            if checked.state == TriageState.LATE:
                self.logger.warning(
                    "Ticket %d is past its target. "  # noqa: E501
                    "It is flagged to the maintainers.",
                    checked.ticket,
                )
                flagged.append(checked)
        self.logger.debug("Flagged %d of %d triages.", len(flagged), len(triages))
        return flagged

    def acknowledge(self, triage: Triage) -> Triage:
        """Acknowledge a triaged request that is still on time.

        Args:
            triage (Triage): The triage.

        Returns:
            Triage: The acknowledged triage.

        Raises:
            SETriageTransitionError: When it is not triaged and on time.
        """
        checked = self.check(triage)
        if checked.stage != TriageStage.TRIAGED or checked.state != TriageState.ON_TIME:
            self.logger.error("Ticket %d cannot be acknowledged.", checked.ticket)
            raise SETriageTransitionError(
                f"Invalid stage: {checked.stage.value!r}. "  # noqa: E501
                "Must be triaged and on time to be acknowledged."
            )
        result = self._updated(checked, TriageStage.ACKNOWLEDGED, checked.state)
        self.logger.info("Acknowledged ticket %d.", result.ticket)
        return result

    def resolve(self, triage: Triage) -> Triage:
        """Resolve an acknowledged or late request.

        Args:
            triage (Triage): The triage.

        Returns:
            Triage: The resolved triage.

        Raises:
            SETriageTransitionError: When it is neither acknowledged nor late, or already resolved.
        """
        checked = self.check(triage)
        if checked.stage == TriageStage.RESOLVED or (
            checked.stage == TriageStage.TRIAGED and checked.state != TriageState.LATE
        ):
            self.logger.error("Ticket %d cannot be resolved.", checked.ticket)
            raise SETriageTransitionError(
                f"Invalid stage: {checked.stage.value!r}. "  # noqa: E501
                "Must be acknowledged or late to be resolved."
            )
        result = self._updated(checked, TriageStage.RESOLVED, checked.state)
        self.logger.info("Resolved ticket %d.", result.ticket)
        return result

    async def create(self, payload: TriageCreation) -> Triage:
        """Set the triage of one ticket.

        Args:
            payload (TriageCreation): The ticket, the severity the maintainer confirmed and the rank.

        Returns:
            Triage: The triage, with its target, its target times and its time left counted from now.
        """
        target = self._target_for(payload.severity)
        now = self._now()
        acknowledge_by: Optional[datetime] = None
        resolve_by: Optional[datetime] = None
        if target.acknowledge_within_h is not None:
            acknowledge_by = now + timedelta(hours=target.acknowledge_within_h)
        if target.resolve_within_h is not None:
            resolve_by = now + timedelta(hours=target.resolve_within_h)
        self.logger.debug("Severity %s gives targets %s and %s.", payload.severity, acknowledge_by, resolve_by)
        created = Triage(
            ticket=payload.ticket,
            severity=payload.severity,
            priority=payload.priority,
            acknowledge_by=acknowledge_by,
            resolve_by=resolve_by,
            resolve_at_next_release=target.resolve_at_next_release,
            target=target,
        )
        result = self._updated(created, created.stage, created.state)
        self.logger.info("Set the triage of ticket %d.", result.ticket)
        return result

    async def get(self, key: int) -> Optional[Triage]:
        """Refuse the read of one triage.

        Args:
            key (int): The ticket number.

        Returns:
            Optional[Triage]: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("get")

    async def update(self, key: int, change: NoPayload) -> Triage:
        """Refuse the change of one triage.

        Args:
            key (int): The ticket number.
            change (NoPayload): Nothing.

        Returns:
            Triage: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("update")

    async def delete(self, key: int) -> None:
        """Refuse the deletion of one triage.

        Args:
            key (int): The ticket number.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("delete")

    async def list(self, query: NoPayload) -> ListPage:
        """Refuse the listing of triages.

        Args:
            query (NoPayload): Nothing.

        Returns:
            ListPage: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("list")
