from __future__ import annotations

from typing import List, Optional, Union

import sqlalchemy
from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine

from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from tests.support.postgres.postgres_server import PostgresServer


class TicketFiler:
    """Add a USER ticket and one submission of it with the owner's user, as the tests of the requests need them."""

    def __init__(self, server: PostgresServer, database: str) -> None:
        """Open an asynchronous engine of the owner on the database.

        Args:
            server (PostgresServer): The server of the test.
            database (str): The name of the database.
        """
        self.engine: AsyncEngine = create_async_engine(
            server.url(server.OWNER_USER, server.owner_password, database, "postgresql+psycopg")
        )

    async def file(
        self,
        number: Optional[int],
        company: Union[str, CompanyId],
        reporter: str,
        submission_id: Union[str, RecordId],
        route: str = "public-issue",
        kind: str = "bug",
        feature: Optional[int] = None,
        text: Optional[str] = None,
        examples: Optional[List[str]] = None,
        security: bool = False,
        advisory_id: Optional[str] = None,
        filed: bool = False,
    ) -> None:
        """Add the ticket when there is one and it is new, then the submission.

        Args:
            number (Optional[int]): The number of the ticket, or ``None`` when the record has no ticket.
            company (Union[str, CompanyId]): The company of the submission.
            reporter (str): The reporter of the submission.
            submission_id (Union[str, RecordId]): The identifier of the submission.
            route (str): The route of the submission.
            kind (str): The kind of the submission.
            feature (Optional[int]): The number of the feature of the submission, if any.
            text (Optional[str]): The text of the submission, or a default one derived from its identifier.
            examples (Optional[List[str]]): The examples of the submission, none by default.
            security (bool): Whether the submission is a security report.
            advisory_id (Optional[str]): The identifier of the private advisory, if any.
            filed (bool): Whether every step of the route is done.
        """
        owner = company.value if isinstance(company, CompanyId) else company
        submission = submission_id.value if isinstance(submission_id, RecordId) else submission_id
        async with self.engine.begin() as connection:
            if number is not None:
                await connection.execute(
                    sqlalchemy.text(
                        "INSERT INTO devops.user_ticket (number, github_id) "
                        "VALUES (CAST(:number AS bigint), CAST(:number AS bigint)) "
                        "ON CONFLICT (number) DO NOTHING"
                    ),
                    {"number": number},
                )
            await connection.execute(
                sqlalchemy.text(
                    'INSERT INTO devops.request (submission_id, company_id, reporter, kind, "text", examples, '
                    "security, route, feature_number, ticket_number, advisory_id, filed) VALUES (:submission_id, "
                    ":company, :reporter, :kind, :body, :examples, :security, :route, :feature, :number, "
                    ":advisory, :filed)"
                ),
                {
                    "submission_id": submission,
                    "company": owner,
                    "reporter": reporter,
                    "kind": str(kind),
                    "body": text if text is not None else f"Text of {submission}.",
                    "examples": examples or [],
                    "security": security,
                    "advisory": advisory_id,
                    "filed": filed,
                    "route": str(route),
                    "feature": feature,
                    "number": number,
                },
            )

    async def close(self) -> None:
        """Dispose the engine."""
        await self.engine.dispose()
