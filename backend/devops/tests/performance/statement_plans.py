from __future__ import annotations

from contextlib import contextmanager
from typing import Dict, Iterator, List, Tuple, Union

import psycopg
from pydantic import JsonValue
from sqlalchemy import event
from sqlalchemy.ext.asyncio import AsyncEngine


class StatementPlans:
    """Capture the statements the service runs, and ask PostgreSQL for their plan.

    Attributes:
        connection (Dict[str, Union[str, int]]): The arguments that open the owner's connection.
        engine (AsyncEngine): The engine of the service, whose statements are captured.
        statements (List[Tuple[str, Dict[str, JsonValue]]]): The statements of the last capture, with their parameters.
    """

    def __init__(self, engine: AsyncEngine, connection: Dict[str, Union[str, int]]) -> None:
        """Keep the engine to capture and the connection that asks for the plans.

        Args:
            engine (AsyncEngine): The engine of the service, whose statements are captured.
            connection (Dict[str, Union[str, int]]): The arguments that open the owner's connection.
        """
        self.engine = engine
        self.connection = connection
        self.statements: List[Tuple[str, Dict[str, JsonValue]]] = []

    def _record(self, link, cursor, statement, parameters, context, executemany) -> None:
        """Keep a statement that reads, with its parameters, when the engine is about to run it.

        Args:
            link (DBAPIConnection): The database connection that runs the statement.
            cursor (DBAPICursor): The cursor that runs the statement.
            statement (str): The text of the statement.
            parameters (Dict[str, JsonValue]): The parameters of the statement.
            context (ExecutionContext): The execution context of the statement.
            executemany (bool): Whether the statement runs for several sets of parameters.

        Notes:
            Only a ``SELECT`` or ``WITH`` statement with named parameters is kept.
        """
        if statement.lstrip().upper().startswith(("SELECT", "WITH")) and isinstance(parameters, dict):
            self.statements.append((statement, dict(parameters)))

    def _nodes(self, plan: JsonValue) -> List[Dict[str, JsonValue]]:
        """Collect a plan node and, below it, all the nodes of its sub-plans.

        Args:
            plan (JsonValue): The node of the plan, which may hold sub-plans.

        Returns:
            List[Dict[str, JsonValue]]: The node and all the nodes below it, or nothing when ``plan`` is no node.
        """
        found: List[Dict[str, JsonValue]] = []
        if isinstance(plan, dict):
            found.append(plan)
            children = plan.get("Plans", [])
            if isinstance(children, list):
                for child in children:
                    found.extend(self._nodes(child))
        return found

    @contextmanager
    def capture(self) -> Iterator[List[Tuple[str, Dict[str, JsonValue]]]]:
        """Collect every select the engine runs while the block lasts, as its text and its parameters.

        Yields:
            List[Tuple[str, Dict[str, JsonValue]]]: The list that fills with the statements as the engine runs them.
        """
        self.statements = []
        listener = self._record
        event.listen(self.engine.sync_engine, "before_cursor_execute", listener)
        try:
            yield self.statements
        finally:
            event.remove(self.engine.sync_engine, "before_cursor_execute", listener)

    def explain(self, statement: str, parameters: Dict[str, JsonValue]) -> List[Dict[str, JsonValue]]:
        """Return the nodes of the plan of a statement, planned with table scans made the dearest choice.

        Args:
            statement (str): The text of the statement.
            parameters (Dict[str, JsonValue]): The parameters of the statement.

        Returns:
            List[Dict[str, JsonValue]]: Every node of the plan.

        Notes:
            A plan read with ``enable_seqscan`` off holds a ``Seq Scan`` only when no index can serve the statement.
        """
        with psycopg.connect(**self.connection, autocommit=True) as link:
            link.execute("SET enable_seqscan = off")
            row = link.execute("EXPLAIN (FORMAT JSON) " + statement, parameters).fetchone()
        assert row is not None
        return self._nodes(row[0][0]["Plan"])

    def problems(self, name: str, statement: str, parameters: Dict[str, JsonValue]) -> List[str]:
        """Return what is wrong with the plan of a statement: a table read in full, or no index read at all.

        Args:
            name (str): The name of the statement, written in each problem.
            statement (str): The text of the statement.
            parameters (Dict[str, JsonValue]): The parameters of the statement.

        Returns:
            List[str]: One line per problem, empty when the plan reads an index and no table in full.
        """
        nodes = self.explain(statement, parameters)
        types = [str(node.get("Node Type")) for node in nodes]
        found: List[str] = []
        for node in nodes:
            if node.get("Node Type") == "Seq Scan":
                found.append(f"{name}: reads all of {node.get('Relation Name')}")
        if not any("Index" in kind for kind in types):
            found.append(f"{name}: reads no index ({', '.join(types)})")
        return found
