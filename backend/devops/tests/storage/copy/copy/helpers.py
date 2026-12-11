from __future__ import annotations

from datetime import UTC, datetime
from typing import Dict, List, Protocol, Tuple

from pydantic import JsonValue

from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.masked import MaskedCopy
from erp_models.schema.responses.copy.enums import CopyState


class Statements(Protocol):
    """What the ``statements`` fixture offers: the statements sent to the database, and a way to start again."""

    @property
    def count(self) -> int:
        """Give the number of statements sent to the database since the last reset.

        Returns:
            int: The number of statements.
        """
        ...

    def reset(self) -> None:
        """Start counting the statements again from zero."""
        ...


def a_copy(run_id: str = "run-1", logs: Tuple[str, ...] = ("one line", "two lines", "three lines")) -> MaskedCopy:
    """Build a ready masked copy of a run, with two record types, three logs, two events and two metrics.

    Args:
        run_id (str): The identifier of the run.
        logs (Tuple[str, ...]): The log lines of the copy.

    Returns:
        MaskedCopy: The copy of the company ``C-laptop-seeded``.
    """
    return MaskedCopy(
        run_id=RecordId(value=run_id),
        company_id=CompanyId(value="C-laptop-seeded"),
        country="FR",
        state=CopyState.READY,
        refreshed_at=datetime(2027, 3, 1, 10, 0, tzinfo=UTC),
        records={
            "customers": [{"id": "CU-1", "name": "[masked]"}, {"id": "CU-2", "name": "[masked]"}],
            "users": [{"id": "US-1", "role": "admin"}],
        },
        logs=list(logs),
        events=[{"kind": "invoice.failed"}, {"kind": "invoice.paid"}],
        metrics={"error_rate": 0.02, "http_requests_per_minute": 12.0},
    )


def a_big_copy(run_id: str, records: int) -> MaskedCopy:
    """Build a ready masked copy of a run whose customers, logs and events are as many as asked.

    Args:
        run_id (str): The identifier of the run.
        records (int): The number of customers, logs and events.

    Returns:
        MaskedCopy: The copy.
    """
    customers: List[Dict[str, JsonValue]] = [{"id": f"CU-{number}", "name": "[masked]"} for number in range(records)]
    return a_copy(run_id).model_copy(
        update={
            "records": {"customers": customers},
            "logs": [f"line {number}" for number in range(records)],
            "events": [{"kind": f"event-{number}"} for number in range(records)],
        }
    )
