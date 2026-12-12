from __future__ import annotations

import socket
from typing import Dict, List, Optional

from pydantic import JsonValue
from sqlalchemy import Connection, text

from erp_models.events.envelope import EventEnvelope
from erp_models.ids.company_id import CompanyId

COMPANY = "C-TEST-1"


def create_customers_table(connection: Connection, schema: str) -> None:
    """Create the synthetic ``customers`` table that stands for the caller's change, and commit.

    Args:
        connection (Connection): The connection that creates the table.
        schema (str): The schema that holds the table.
    """
    connection.execute(
        text(f'CREATE TABLE IF NOT EXISTS "{schema}".customers (id integer PRIMARY KEY, name text NOT NULL)')
    )
    connection.commit()


def insert_customer(connection: Connection, schema: str, customer_id: int, name: str) -> None:
    """Insert one synthetic customer in the connection's open transaction.

    Args:
        connection (Connection): The connection whose transaction receives the row.
        schema (str): The schema that holds the table.
        customer_id (int): The identifier of the customer.
        name (str): The name of the customer.
    """
    connection.execute(
        text(f'INSERT INTO "{schema}".customers (id, name) VALUES (:id, :name)'), {"id": customer_id, "name": name}
    )


def customer_names(connection: Connection, schema: str) -> List[str]:
    """Read the names of the customers the connection sees, ordered by identifier.

    Args:
        connection (Connection): The connection that reads.
        schema (str): The schema that holds the table.

    Returns:
        List[str]: The name of each customer visible to the connection.
    """
    rows = connection.execute(text(f'SELECT name FROM "{schema}".customers ORDER BY id'))
    return [row[0] for row in rows]


def count_events(connection: Connection, schema: str) -> int:
    """Count every row of the outbox table the connection sees.

    Args:
        connection (Connection): The connection that counts.
        schema (str): The schema that holds the table.

    Returns:
        int: The number of events, waiting and published.
    """
    return int(connection.execute(text(f'SELECT count(*) FROM "{schema}".outbox_event')).scalar_one())


def count_values(connection: Connection, schema: str) -> int:
    """Count every row of the value table of the outbox that the connection sees.

    Args:
        connection (Connection): The connection that counts.
        schema (str): The schema that holds the tables.

    Returns:
        int: The number of value rows of the events, waiting and published.
    """
    return int(connection.execute(text(f'SELECT count(*) FROM "{schema}".outbox_event_value')).scalar_one())


def an_envelope(
    event_type: str = "customer.created",
    company: str = COMPANY,
    payload: Optional[Dict[str, JsonValue]] = None,
) -> EventEnvelope:
    """Build a synthetic envelope with a fresh identifier.

    Args:
        event_type (str): The type of the event.
        company (str): The company that the event is about.
        payload (Optional[Dict[str, JsonValue]]): The payload, or ``None`` for a nested sample.

    Returns:
        EventEnvelope: The envelope, valid and never written.
    """
    body: Dict[str, JsonValue] = payload if payload is not None else {"name": "Acme", "lines": [{"n": 1}, {"n": 2}]}
    return EventEnvelope(event_type=event_type, company_id=CompanyId(value=company), payload=body)


def age_events(connection: Connection, schema: str, sequences: List[int], days: int) -> None:
    """Move the dates of the given events back, keeping a waiting event waiting, and commit.

    Args:
        connection (Connection): The connection that updates the rows.
        schema (str): The schema that holds the table.
        sequences (List[int]): The sequences of the events to age.
        days (int): The number of days to move their dates back.
    """
    connection.execute(
        text(
            f'UPDATE "{schema}".outbox_event SET occurred_at = now() - make_interval(days => :days), '
            "published_at = CASE WHEN published_at IS NULL THEN NULL "
            "ELSE now() - make_interval(days => :days) END WHERE sequence = ANY(:sequences)"
        ),
        {"days": days, "sequences": sequences},
    )
    connection.commit()


def fill_events(connection: Connection, schema: str, count: int, published: bool) -> None:
    """Insert synthetic events straight in the tables, all published or all waiting, with an empty payload, and commit.

    Args:
        connection (Connection): The connection that writes the rows.
        schema (str): The schema that holds the table.
        count (int): The number of events to insert.
        published (bool): Whether the events are published, or waiting.
    """
    marker = "now()" if published else "CAST(NULL AS timestamptz)"
    kind = "published" if published else "waiting"
    connection.execute(
        text(
            f'INSERT INTO "{schema}".outbox_event (event_id, event_type, company_id, occurred_at, published_at) '
            "SELECT md5(random()::text || :kind || i::text), 'customer.created', 'C-TEST-1', now(), "
            f"{marker} FROM generate_series(1, :count) AS i"
        ),
        {"count": count, "kind": kind},
    )
    connection.execute(
        text(
            f'INSERT INTO "{schema}".outbox_event_value (event_id, path, kind) '
            f"SELECT e.event_id, '', 'empty-object' FROM \"{schema}\".outbox_event e "
            f'WHERE NOT EXISTS (SELECT 1 FROM "{schema}".outbox_event_value v WHERE v.event_id = e.event_id)'
        )
    )
    connection.commit()


def analyse(connection: Connection, schema: str) -> None:
    """Refresh the statistics of the outbox tables, so that the planner has the real sizes.

    Args:
        connection (Connection): The connection that analyses the table.
        schema (str): The schema that holds the table.
    """
    connection.execute(text(f'ANALYZE "{schema}".outbox_event'))
    connection.execute(text(f'ANALYZE "{schema}".outbox_event_value'))
    connection.commit()


def closed_port() -> int:
    """Find a local port on which nothing listens.

    Returns:
        int: The port number.
    """
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        return int(probe.getsockname()[1])


def error_texts(error: BaseException) -> List[str]:
    """Collect the text of an error and of every cause or context behind it.

    Args:
        error (BaseException): The error to unfold.

    Returns:
        List[str]: The type and message of each error, from the outer one to the inner one.
    """
    texts: List[str] = []
    current: Optional[BaseException] = error
    while current is not None:
        texts.append(f"{type(current).__name__}: {current}")
        current = current.__cause__ or current.__context__
    return texts
