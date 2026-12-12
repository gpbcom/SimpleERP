from __future__ import annotations

from typing import Dict, List, Optional, Sequence, Union

import sqlalchemy
from pydantic import JsonValue
from sqlalchemy import event
from sqlalchemy.engine.interfaces import DBAPICursor, ExecutionContext
from sqlalchemy.ext.asyncio import AsyncEngine


class StatementRecorder:
    """Record every statement an engine sends to the server, to count them and to read their text.

    Attributes:
        statements (List[str]): Every statement run since ``attach``, in order.
        executemany (List[bool]): Whether each statement ran once for several parameter sets.
        engine (Optional[sqlalchemy.Engine]): The engine listened to, or ``None`` when detached.
    """

    def __init__(self) -> None:
        """Create a recorder that listens to nothing yet."""
        self.statements: List[str] = []
        self.executemany: List[bool] = []
        self.engine: Optional[sqlalchemy.Engine] = None

    def record(
        self,
        connection: sqlalchemy.Connection,
        cursor: DBAPICursor,
        statement: str,
        parameters: Union[Sequence[JsonValue], Dict[str, JsonValue], None],
        context: Optional[ExecutionContext],
        executemany: bool,
    ) -> None:
        """Keep one statement, as the engine listener does before each execution.

        Args:
            connection (sqlalchemy.Connection): The connection that sends the statement.
            cursor (DBAPICursor): The cursor that runs the statement.
            statement (str): The SQL text.
            parameters (Union[Sequence[JsonValue], Dict[str, JsonValue], None]): The parameters of the statement.
            context (Optional[ExecutionContext]): The execution context.
            executemany (bool): Whether the statement runs for several parameter sets.
        """
        self.statements.append(statement)
        self.executemany.append(executemany)

    def attach(self, engine: AsyncEngine) -> None:
        """Start recording the statements of an engine, from an empty list.

        Args:
            engine (AsyncEngine): The engine to listen to.
        """
        self.reset()
        self.engine = engine.sync_engine
        event.listen(self.engine, "before_cursor_execute", self.record)

    def reset(self) -> None:
        """Forget the statements recorded so far."""
        self.statements = []
        self.executemany = []

    def count_starting_with(self, prefix: str) -> int:
        """Count the recorded statements that start with a text, whatever its case.

        Args:
            prefix (str): The beginning of the statements to count, such as ``INSERT INTO``.

        Returns:
            int: The number of statements.
        """
        return sum(1 for statement in self.statements if statement.lstrip().upper().startswith(prefix.upper()))

    def detach(self) -> None:
        """Stop recording, keeping what was recorded."""
        if self.engine is not None and event.contains(self.engine, "before_cursor_execute", self.record):
            event.remove(self.engine, "before_cursor_execute", self.record)
        self.engine = None
