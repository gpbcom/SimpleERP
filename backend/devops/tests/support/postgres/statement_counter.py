from __future__ import annotations

from typing import Dict, Sequence, Union

import sqlalchemy
from pydantic import JsonValue
from sqlalchemy import event
from sqlalchemy.engine.interfaces import DBAPICursor, ExecutionContext
from sqlalchemy.ext.asyncio import AsyncEngine


class StatementCounter:
    """Count the statements an engine sends to the server, to compare a list of 10 rows with one of 1,000."""

    def __init__(self, engine: AsyncEngine) -> None:
        """Start counting the statements that the engine sends.

        Args:
            engine (AsyncEngine): The engine to watch.
        """
        self.count = 0
        self.engine = engine.sync_engine
        event.listen(self.engine, "before_cursor_execute", self.record)

    def record(
        self,
        connection: sqlalchemy.Connection,
        cursor: DBAPICursor,
        statement: str,
        parameters: Union[Sequence[JsonValue], Dict[str, JsonValue], None],
        context: Union[ExecutionContext, None],
        executemany: bool,
    ) -> None:
        """Count one statement, as the engine listener does before each execution.

        Args:
            connection (sqlalchemy.Connection): The connection that sends the statement.
            cursor (DBAPICursor): The cursor that runs the statement.
            statement (str): The SQL text.
            parameters (Union[Sequence[JsonValue], Dict[str, JsonValue], None]): The parameters of the statement.
            context (Union[ExecutionContext, None]): The execution context.
            executemany (bool): Whether the statement runs for several parameter sets.
        """
        self.count += 1

    def reset(self) -> None:
        """Set the count back to zero."""
        self.count = 0

    def detach(self) -> None:
        """Stop listening to the engine, when the listener is still attached."""
        if event.contains(self.engine, "before_cursor_execute", self.record):
            event.remove(self.engine, "before_cursor_execute", self.record)
