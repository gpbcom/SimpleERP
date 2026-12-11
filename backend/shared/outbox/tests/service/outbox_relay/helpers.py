from __future__ import annotations

from typing import List

from sqlalchemy import Connection, text

from erp_models.events.envelope import EventEnvelope
from erp_models.ids.company_id import CompanyId
from erp_outbox.storage.outbox import OutboxStore


def create_customers(connection: Connection, schema: str) -> None:
    """Create the synthetic ``customers`` table the caller's change writes to.

    Args:
        connection (Connection): The connection that creates and commits the table.
        schema (str): The schema of the table.
    """
    connection.execute(
        text(f'CREATE TABLE IF NOT EXISTS "{schema}".customers (id INTEGER PRIMARY KEY, name TEXT NOT NULL)')
    )
    connection.commit()


def an_envelope(event_type: str = "customer.created", company: str = "C-12") -> EventEnvelope:
    """Build a synthetic event with only its required fields.

    Args:
        event_type (str): The type of the event.
        company (str): The identifier of the company of the event.

    Returns:
        EventEnvelope: The envelope.
    """
    return EventEnvelope(event_type=event_type, company_id=CompanyId(value=company))


def write_change(
    connection: Connection,
    store: OutboxStore[Connection],
    schema: str,
    customer_id: int,
    envelope: EventEnvelope,
) -> None:
    """Write a synthetic customer and its event in the caller's open transaction, without committing.

    Args:
        connection (Connection): The connection of the open transaction.
        store (OutboxStore[Connection]): The outbox the event is added to.
        schema (str): The schema of the customers table.
        customer_id (int): The identifier of the customer to insert.
        envelope (EventEnvelope): The event written with the customer.
    """
    connection.execute(
        text(f'INSERT INTO "{schema}".customers (id, name) VALUES (:id, :name)'),
        {"id": customer_id, "name": f"Customer {customer_id}"},
    )
    store.add(connection, envelope)


def count_customers(connection: Connection, schema: str) -> int:
    """Count the synthetic customers.

    Args:
        connection (Connection): The connection to read with.
        schema (str): The schema of the customers table.

    Returns:
        int: The number of customers.
    """
    return int(connection.execute(text(f'SELECT COUNT(*) FROM "{schema}".customers')).scalar_one())


def count_events(connection: Connection, schema: str) -> int:
    """Count every row of the outbox, published or not.

    Args:
        connection (Connection): The connection to read with.
        schema (str): The schema of the outbox table.

    Returns:
        int: The number of rows.
    """
    return int(connection.execute(text(f'SELECT COUNT(*) FROM "{schema}".outbox_event')).scalar_one())


def write_events(store: OutboxStore[Connection], count: int, prefix: str = "customer.event") -> List[EventEnvelope]:
    """Write ``count`` events in one committed transaction and return them in write order.

    Args:
        store (OutboxStore[Connection]): The outbox to write to, whose table is created when missing.
        count (int): How many events to write.
        prefix (str): The start of each event type, followed by the event's number.

    Returns:
        List[EventEnvelope]: The envelopes written, in write order.
    """
    envelopes = [an_envelope(f"{prefix}{number}") for number in range(count)]
    connection = store.connect()
    try:
        store.create_table(connection)
        for envelope in envelopes:
            store.add(connection, envelope)
        store.commit(connection)
    finally:
        store.disconnect(connection)
    return envelopes


def waiting_count(store: OutboxStore[Connection]) -> int:
    """Count the events that still wait, from a connection of their own.

    Args:
        store (OutboxStore[Connection]): The outbox to read.

    Returns:
        int: The number of events not yet published.
    """
    connection = store.connect()
    try:
        return len(store.pending(connection, 1_000_000))
    finally:
        store.disconnect(connection)


def backdate(connection: Connection, schema: str, sequence: int, days: int, published: bool) -> None:
    """Move an event ``days`` into the past, and mark it published then when ``published`` is true.

    Args:
        connection (Connection): The connection that updates and commits the row.
        schema (str): The schema of the outbox table.
        sequence (int): The sequence number of the event.
        days (int): How many days into the past to move the event.
        published (bool): Whether the event is also marked published, as of that day.
    """
    column = "published_at = now() - make_interval(days => :days), " if published else ""
    connection.execute(
        text(
            f'UPDATE "{schema}".outbox_event '
            f"SET {column}occurred_at = now() - make_interval(days => :days) WHERE sequence = :sequence"
        ),
        {"days": days, "sequence": sequence},
    )
    connection.commit()
