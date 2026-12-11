from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.service.github.user.ticket.ticket import UserTicketService
from erp_devops.storage.bases.database import Database
from erp_devops.storage.request.request import RequestRepository
from erp_models.configuration.github.app import GithubAppConfig
from erp_models.configuration.request.intake import IntakeConfig
from erp_models.ids.record_id import RecordId
from erp_models.records.request.enums import RequestKind
from erp_models.schema.responses.github.user.ticket.draft import TicketDraft
from tests.service.github.user.ticket.ticket.helpers import a_record, save_records


class TestUserTicketDraft:
    """The tests of the draft of the next user ticket, which is the first stored request not yet filed."""

    @pytest.fixture
    def intake(self, tmp_path: Path) -> IntakeConfig:
        """Build an intake configuration whose secrets folder is in the folder of the test.

        Args:
            tmp_path (Path): The temporary folder of the test.

        Returns:
            IntakeConfig: The intake configuration.
        """
        return IntakeConfig(secrets_dir=str(tmp_path / "secrets"))

    @pytest.fixture
    def requests(self, database: Database) -> RequestRepository:
        """Build the repository of the requests on the database of the test.

        Args:
            database (Database): The open database of the test.

        Returns:
            RequestRepository: The repository of the requests.
        """
        return RequestRepository(database)

    @pytest.fixture
    def service(self, intake: IntakeConfig, database: Database) -> UserTicketService:
        """Build the service of the user tickets, with the default GitHub App configuration.

        Args:
            intake (IntakeConfig): The intake configuration.
            database (Database): The open database of the test.

        Returns:
            UserTicketService: The service under test.
        """
        return UserTicketService(intake, GithubAppConfig(), database)

    async def test_the_draft_is_the_first_request_not_filed_yet(
        self, service: UserTicketService, requests: RequestRepository
    ) -> None:
        """Check that the draft is made from the first unfiled request, with its reference, labels and reporter.

        Args:
            service (UserTicketService): The service under test.
            requests (RequestRepository): The repository of the requests.
        """
        for record in [
            a_record("sub-0001"),
            a_record("sub-0002", kind=RequestKind.FEATURE, filed=False),
            a_record("sub-0003", filed=False),
        ]:
            await save_records(requests, [record])

        draft = await service.draft()

        assert isinstance(draft, TicketDraft)
        assert isinstance(draft.reference, RecordId)
        assert draft.model_dump(mode="json") == {
            "reference": "sub-0002",
            "component_label": "USER-FEATURE-REQUEST",
            "labels": ["USER-FEATURE-REQUEST", "needs-maintainer-approval"],
            "reporter": "Ada",
        }

    async def test_no_draft_when_no_request_is_stored(self, service: UserTicketService) -> None:
        """Check that there is no draft when no request is stored.

        Args:
            service (UserTicketService): The service under test.
        """
        assert await service.draft() is None

    async def test_no_draft_when_every_request_is_filed(
        self, service: UserTicketService, requests: RequestRepository
    ) -> None:
        """Check that there is no draft when the only stored request is filed.

        Args:
            service (UserTicketService): The service under test.
            requests (RequestRepository): The repository of the requests.
        """
        await save_records(requests, [a_record("sub-0001")])

        assert await service.draft() is None

    async def test_a_security_report_that_waits_is_never_a_draft(
        self, service: UserTicketService, requests: RequestRepository
    ) -> None:
        """Check that an unfiled security report is skipped and the draft is the unfiled public request.

        Args:
            service (UserTicketService): The service under test.
            requests (RequestRepository): The repository of the requests.
        """
        await save_records(requests, [a_record("sub-0001", security=True, filed=False)])
        await save_records(requests, [a_record("sub-0002", filed=False)])

        draft = await service.draft()

        assert draft is not None
        assert draft.reference == RecordId(value="sub-0002")
        assert str(draft.reference) == "sub-0002"
