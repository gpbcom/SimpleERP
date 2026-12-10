from __future__ import annotations

# Standard library imports
from typing import Dict, List, Optional, Sequence, Union

# Third-party imports
import sqlalchemy
from pydantic import JsonValue
from sqlalchemy import event
from sqlalchemy.engine.interfaces import DBAPICursor, ExecutionContext


class StatementRecorder:
    """Record every statement an engine runs, with its parameters, to count them and to explain one.

    Attributes:
        statements (List[str]): Every statement run since ``attach``, in order.
        parameters (List[Union[Sequence[JsonValue], Dict[str, JsonValue], None]]): The parameters of each statement.
        engine (Optional[sqlalchemy.Engine]): The engine listened to, or ``None`` when detached.
    """

    def __init__(self) -> None:
        """Create a recorder that listens to nothing yet."""
        self.statements: List[str] = []
        self.parameters: List[Union[Sequence[JsonValue], Dict[str, JsonValue], None]] = []
        self.engine: Optional[sqlalchemy.Engine] = None

    ############################
    # Internal Helpers Methods #
    ############################

    def _record(
        self,
        connection: sqlalchemy.Connection,
        cursor: DBAPICursor,
        statement: str,
        parameters: Union[Sequence[JsonValue], Dict[str, JsonValue], None],
        context: Optional[ExecutionContext],
        executemany: bool,
    ) -> None:
        """Keep one statement with its parameters.

        Args:
            connection (sqlalchemy.Connection): The connection that runs it.
            cursor (DBAPICursor): The cursor that runs it.
            statement (str): The statement text.
            parameters (Union[Sequence[JsonValue], Dict[str, JsonValue], None]): Its parameters.
            context (Optional[ExecutionContext]): The execution context.
            executemany (bool): Whether the statement runs once per parameter set.

        Notes:
            - Of an ``executemany`` call, the first parameter set is kept.
        """
        kept = parameters
        if executemany and isinstance(parameters, (list, tuple)) and parameters:
            kept = parameters[0]
        self.statements.append(statement)
        self.parameters.append(kept)

    ############################
    # Publicly Exposed Methods #
    ############################

    def attach(self, engine: sqlalchemy.Engine) -> None:
        """Start recording the statements of an engine, from an empty list.

        Args:
            engine (sqlalchemy.Engine): The engine to listen to.

        Notes:
            - Each call clears ``statements`` and ``parameters``, so a count covers one attach and its detach.
        """
        self.statements = []
        self.parameters = []
        self.engine = engine
        event.listen(engine, "before_cursor_execute", self._record)

    def detach(self) -> None:
        """Stop recording, keeping what was recorded."""
        if self.engine is not None:
            event.remove(self.engine, "before_cursor_execute", self._record)
            self.engine = None

    def explain(self, connection: sqlalchemy.Connection, position: int = -1) -> str:
        """Return the query plan of one recorded statement, run with its own parameters.

        Args:
            connection (sqlalchemy.Connection): The connection that runs ``EXPLAIN``.
            position (int): The index of the statement among ``statements``, the last one by default.

        Returns:
            str: The lines of the plan, one per line.
        """
        statement = self.statements[position]
        parameters = self.parameters[position]
        rows = connection.exec_driver_sql(f"EXPLAIN {statement}", parameters or ()).all()
        return "\n".join(str(row[0]) for row in rows)
