from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Optional

# Third-party imports
from pydantic import JsonValue

# First-party imports
from erp_devops.models.github.enums import UserTicketLabel
from erp_devops.models.reads.enums import TicketState, TriageSeverity, TriageState
from erp_devops.models.reads.tickets.exceptions import SEInvalidTriageSummaryException
from erp_devops.models.reads.tickets.triage_summary import TriageSummary


class TicketLabelReader:
    """Read what a USER ticket is, from the labels of its GitHub issue (E-F25-03, E-F25-11).

    Attributes:
        SEVERITY_PREFIX (str): What starts the label that holds the severity.
        PRIORITY_PREFIX (str): What starts the label that holds the priority.
        TRIAGE_PREFIX (str): What starts the label that holds the state of the triage.
        logger (Logger): Logger instance.

    Notes:
        - The ticket states Late and Flagged are the labels ``late`` and ``flagged``, and a ticket with neither is
          open (E-F25-03).
        - The triage is the labels ``severity:<value>``, ``priority:<number>`` and ``triage:<value>``. **A label
          that holds no valid value is ignored for the default**, so that a wrong label never hides a ticket.
    """

    SEVERITY_PREFIX: ClassVar[str] = "severity:"
    PRIORITY_PREFIX: ClassVar[str] = "priority:"
    TRIAGE_PREFIX: ClassVar[str] = "triage:"

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Initialise the reader.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _value_of(self, labels: List[str], prefix: str) -> Optional[str]:
        """Find the value of the first label that starts with a prefix.

        Args:
            labels (List[str]): The labels of the issue.
            prefix (str): The prefix, with its colon.

        Returns:
            Optional[str]: What follows the prefix, or ``None`` when no label starts with it.
        """
        for label in labels:
            if label.startswith(prefix):
                return label[len(prefix) :]
        return None

    ############################
    # Publicly Exposed Methods #
    ############################

    def component(self, labels: List[str]) -> Optional[UserTicketLabel]:
        """Find the component label of a ticket.

        Args:
            labels (List[str]): The labels of the issue.

        Returns:
            Optional[UserTicketLabel]: The component label, or ``None`` when the issue is no USER ticket.
        """
        for component in UserTicketLabel:
            if component.value in labels:
                return component
        return None

    def state(self, labels: List[str]) -> TicketState:
        """Find the state of a ticket.

        Args:
            labels (List[str]): The labels of the issue.

        Returns:
            TicketState: Late or Flagged when a label says so, else Open.
        """
        for state in TicketState:
            if state is not TicketState.OPEN and state.value in labels:
                return state
        return TicketState.OPEN

    def triage(self, labels: List[str]) -> TriageSummary:
        """Find the triage of a ticket.

        Args:
            labels (List[str]): The labels of the issue.

        Returns:
            TriageSummary: The severity, the priority and the state the labels give, the default for the rest.
        """
        fields: Dict[str, JsonValue] = {}
        severity = self._value_of(labels, self.SEVERITY_PREFIX)
        if severity in {member.value for member in TriageSeverity}:
            fields["severity"] = severity
        priority = self._value_of(labels, self.PRIORITY_PREFIX)
        if priority is not None and priority.isdecimal() and int(priority) >= 1:
            fields["priority"] = int(priority)
        triage_state = self._value_of(labels, self.TRIAGE_PREFIX)
        if triage_state in {member.value for member in TriageState}:
            fields["state"] = triage_state
        try:
            summary = TriageSummary.model_validate(fields)
        except SEInvalidTriageSummaryException as error:
            self.logger.warning("The triage labels of an issue are not valid (%s).", type(error).__name__)
            return TriageSummary()
        self.logger.debug("Read the triage of an issue.")
        return summary
