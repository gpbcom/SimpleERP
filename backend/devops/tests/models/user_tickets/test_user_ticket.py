from __future__ import annotations

import pytest
from pydantic import JsonValue, ValidationError

from erp_devops.models.github.enums import UserTicketLabel
from erp_devops.models.user_tickets.exceptions.user_ticket_exceptions import (
    SEInvalidUserTicketException,
    SEUserTicketInvalidComponentLabel,
    SEUserTicketInvalidIssue,
    SEUserTicketInvalidReporters,
)
from erp_devops.models.user_tickets.user_ticket import UserTicket


class TestUserTicket:
    def test_defaults(self) -> None:
        ticket = UserTicket(issue=313, component_label=UserTicketLabel.USER_REPORTED_BUG, reporters=1)
        assert ticket.issue == 313
        assert ticket.component_label == UserTicketLabel.USER_REPORTED_BUG
        assert ticket.reporters == 1

    def test_full_valid_construction(self) -> None:
        ticket = UserTicket(issue=9, component_label="USER-FEATURE-REQUEST", reporters=4)
        assert ticket.component_label is UserTicketLabel.USER_FEATURE_REQUEST
        assert (ticket.issue, ticket.reporters) == (9, 4)

    @pytest.mark.parametrize(
        ("name", "error"),
        [
            ("issue", SEUserTicketInvalidIssue),
            ("component_label", SEUserTicketInvalidComponentLabel),
            ("reporters", SEUserTicketInvalidReporters),
        ],
    )
    def test_none_becomes_the_default(self, name: str, error: type[Exception]) -> None:
        values: dict[str, JsonValue] = {"issue": 313, "component_label": "USER-REPORTED-BUG", "reporters": 2}
        values[name] = None
        with pytest.raises(error):
            UserTicket(**values)

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("issue", 0, SEUserTicketInvalidIssue),
            ("issue", -3, SEUserTicketInvalidIssue),
            ("issue", True, SEUserTicketInvalidIssue),
            ("issue", "313", SEUserTicketInvalidIssue),
            ("issue", 1.5, SEUserTicketInvalidIssue),
            ("component_label", "USER", SEUserTicketInvalidComponentLabel),
            ("component_label", "", SEUserTicketInvalidComponentLabel),
            ("component_label", 7, SEUserTicketInvalidComponentLabel),
            ("component_label", True, SEUserTicketInvalidComponentLabel),
            ("reporters", 0, SEUserTicketInvalidReporters),
            ("reporters", -1, SEUserTicketInvalidReporters),
            ("reporters", True, SEUserTicketInvalidReporters),
            ("reporters", "2", SEUserTicketInvalidReporters),
            ("reporters", 2.0, SEUserTicketInvalidReporters),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: type[Exception]) -> None:
        values: dict[str, JsonValue] = {"issue": 313, "component_label": "USER-REPORTED-BUG", "reporters": 2}
        values[name] = value
        with pytest.raises(error):
            UserTicket(**values)

    @pytest.mark.parametrize(
        "error",
        [SEUserTicketInvalidIssue, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidReporters],
    )
    def test_every_field_error_shares_the_base_exception(self, error: type[Exception]) -> None:
        assert issubclass(error, SEInvalidUserTicketException)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            UserTicket(issue=313, component_label="USER-REPORTED-BUG", reporters=2, extra="x")

    def test_round_trip(self) -> None:
        ticket = UserTicket(issue=313, component_label=UserTicketLabel.USER_FEATURE_REQUEST, reporters=3)
        assert UserTicket.model_validate(ticket.model_dump()) == ticket
        assert UserTicket.model_validate_json(ticket.model_dump_json()) == ticket
