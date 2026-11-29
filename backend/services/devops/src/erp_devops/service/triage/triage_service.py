from __future__ import annotations

# Standard library imports
from datetime import datetime, timedelta
from logging import Logger, getLogger
from typing import List, Optional

# First-party imports
from erp_devops.models.config.triage_targets.triage_target import TriageTarget
from erp_devops.models.config.triage_targets.triage_targets_config import TriageTargetsConfig
from erp_devops.models.triage.enums import Severity, TriageStage, TriageState
from erp_devops.models.triage.triage import Triage
from erp_devops.models.triage.triage_time_left import TriageTimeLeft
from erp_devops.service.clock.clock import Clock
from erp_devops.service.triage.exceptions import SETriageTransitionError


class TriageService:
    """Everything the application does with the triage of a request.

    Attributes:
        targets (TriageTargetsConfig): The target times of each severity.
        clock (Clock): The source of the current time.
        logger (Logger): Logger instance.

    Notes:
        - A triage is the maintainer's confirmed triage, the agents only propose (BR-F25-07, BR-F25-14).
        - A target is in whole hours from the moment of the triage (BR-F25-14, E-F25-11).
        - A triage is late when the clock is strictly after a target that still applies, and late stays late.
        - **A triage is never changed**: each step returns a new one that the model validates again.
    """

    def __init__(self, targets: TriageTargetsConfig, clock: Clock, logger: Optional[Logger] = None) -> None:
        """Initialise the service.

        Args:
            targets (TriageTargetsConfig): The target times of each severity.
            clock (Clock): The source of the current time.
            logger (Optional[Logger]): Logger instance.
        """
        self.targets = targets
        self.clock = clock
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _updated(self, triage: Triage, stage: TriageStage, state: TriageState) -> Triage:
        """Build a new triage from another with a new stage and state.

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
            return None
        return int((target - now).total_seconds())

    ############################
    # Publicly Exposed Methods #
    ############################

    def target_for(self, severity: Severity) -> TriageTarget:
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

    def triage(self, ticket: int, severity: Severity, priority: int) -> Triage:
        """Set the triage of one ticket.

        Args:
            ticket (int): The number of the user ticket.
            severity (Severity): The severity the maintainer confirmed.
            priority (int): The rank of the request.

        Returns:
            Triage: The triage, with its target times counted from now.
        """
        target = self.target_for(severity)
        now = self.clock.now()
        acknowledge_by: Optional[datetime] = None
        resolve_by: Optional[datetime] = None
        if target.acknowledge_within_h is not None:
            acknowledge_by = now + timedelta(hours=target.acknowledge_within_h)
        if target.resolve_within_h is not None:
            resolve_by = now + timedelta(hours=target.resolve_within_h)
        self.logger.debug("Severity %s gives targets %s and %s.", severity, acknowledge_by, resolve_by)
        result = Triage(
            ticket=ticket,
            severity=severity,
            priority=priority,
            acknowledge_by=acknowledge_by,
            resolve_by=resolve_by,
            resolve_at_next_release=target.resolve_at_next_release,
        )
        self.logger.info("Set the triage of ticket %d.", ticket)
        return result

    def time_left(self, triage: Triage) -> TriageTimeLeft:
        """Count the time left before each target of a triage.

        Args:
            triage (Triage): The triage.

        Returns:
            TriageTimeLeft: The seconds left, ``None`` where no target applies.
        """
        now = self.clock.now()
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

    def check(self, triage: Triage) -> Triage:
        """Mark a triage late when a target that still applies has passed.

        Args:
            triage (Triage): The triage.

        Returns:
            Triage: The triage, late or not, or the same one when it is resolved or already late.
        """
        if triage.stage == TriageStage.RESOLVED or triage.state == TriageState.LATE:
            self.logger.debug("Ticket %d needs no check.", triage.ticket)
            return triage
        left = self.time_left(triage)
        passed = [value for value in (left.acknowledge_left_s, left.resolve_left_s) if value is not None and value < 0]
        if not passed:
            self.logger.debug("Ticket %d is within its targets.", triage.ticket)
            return triage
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
