from __future__ import annotations

import logging
from datetime import datetime
from typing import Callable, Dict, List, Optional, Tuple, Union

import pytest

from erp_devops.service.request.status import RequestStatusService
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.enums import RequestState
from erp_models.records.request.offer.enums import OfferChoice
from erp_models.records.request.status import RequestStatus
from erp_models.schema.requests.request.intake.enums import GithubEventAction, GithubStateReason
from erp_models.schema.requests.request.intake.github_event import GithubRequestEvent
from erp_models.schema.requests.request.request.comment_posting import CommentPosting
from erp_models.schema.requests.request.request.offer_choosing import OfferChoosing
from erp_models.schema.requests.request.request.rating_giving import RatingGiving
from erp_models.schema.requests.request.status.query import RequestStatusQuery
from tests.service.request.status.logs.log_reader import LogReader


class TestRequestStatusLogs:
    """The tests of the logs of the request status service.

    Attributes:
        MODULE (str): The logger of the service.
        ACME (str): The company that reports and comments.
        COMMENT (str): The text of a comment that must never be logged.
    """

    MODULE = "erp_devops.service.request.status"
    ACME = "Acme SARL"
    COMMENT = "Any news about the export?"

    @pytest.fixture
    def reader(self, caplog: pytest.LogCaptureFixture) -> LogReader:
        """Capture the logs from the debug level and give a reader of them.

        Args:
            caplog (pytest.LogCaptureFixture): The captured logs.

        Returns:
            LogReader: The reader of the captured logs.
        """
        caplog.set_level(logging.DEBUG)
        return LogReader(caplog)

    def change_of(self, change: Callable, status: RequestState) -> RequestStatus:
        """Build the status change of request 101 with the release or reason its status needs.

        Args:
            change (Callable): The builder of one status change.
            status (RequestState): The status of the change.

        Returns:
            RequestStatus: The change.
        """
        details: Dict[RequestState, Tuple[Optional[str], Optional[str]]] = {
            RequestState.PLANNED: ("1.2.0", None),
            RequestState.SHIPPED: ("1.2.0", None),
            RequestState.DECLINED: (None, "Too specific"),
        }
        release, reason = details.get(status, (None, None))
        return change(101, status, release=release, reason=reason)

    @pytest.fixture
    async def stage(self, service: RequestStatusService, seed: Callable, change: Callable) -> None:
        """Report three requests: a shipped one, one holding an offer and a plain one.

        Args:
            service (RequestStatusService): The status service under test.
            seed (Callable): The filer of one reported request.
            change (Callable): The builder of one status change.
        """
        await seed("sub-0001", 101)
        await service.create(change(101, RequestState.PLANNED, release="1.2.0"))
        await service.create(change(101, RequestState.SHIPPED, release="1.2.0"))
        await seed("sub-0002", 102)
        await service.offer_factory(102)
        await seed("sub-0003", 103)

    @pytest.mark.parametrize(
        "operation",
        [
            "create",
            "record",
            "offer_factory",
            "study_again",
            "get",
            "get_own",
            "list",
            "list_notices",
            "list_declined",
            "count_declined",
            "list_comments",
            "add_comment",
            "rate",
            "get_factory_offer",
            "choose_factory_offer",
            "update",
            "delete",
        ],
    )
    async def test_every_public_method_starts_with_an_info_line(
        self,
        service: RequestStatusService,
        stage: None,
        change: Callable,
        changed_at: datetime,
        reader: LogReader,
        operation: str,
    ) -> None:
        """Check that each public method, the unsupported ones too, writes a ``Start`` line at ``INFO`` level.

        Args:
            service (RequestStatusService): The status service under test.
            stage (None): The staged requests.
            change (Callable): The builder of one status change.
            changed_at (datetime): The time of the changes.
            reader (LogReader): The reader of the captured logs.
            operation (str): The method called.
        """
        company = CompanyId(value=self.ACME)
        event = GithubRequestEvent(action=GithubEventAction.OPENED, request=103, occurred_at=changed_at)
        reader.caplog.clear()

        match operation:
            case "create":
                await service.create(change(103, RequestState.RECEIVED))
            case "record":
                await service.record(event)
            case "offer_factory":
                await service.offer_factory(103)
            case "study_again":
                await service.study_again(102)
            case "get":
                await service.get(101)
            case "get_own":
                await service.get_own(company, 101)
            case "list":
                await service.list(RequestStatusQuery(company=company))
            case "list_notices":
                await service.list_notices(RequestStatusQuery(company=company))
            case "list_declined":
                await service.list_declined(0, 50)
            case "count_declined":
                await service.count_declined()
            case "list_comments":
                await service.list_comments(company, 101)
            case "add_comment":
                await service.add_comment(company, 101, CommentPosting(text=self.COMMENT))
            case "rate":
                await service.rate(company, 101, RatingGiving(rating=4))
            case "get_factory_offer":
                await service.get_factory_offer(company, 102)
            case "choose_factory_offer":
                await service.choose_factory_offer(company, 102, OfferChoosing(choice=OfferChoice.ACCEPTED))
            case "update":
                with pytest.raises(SEOperationNotSupportedError):
                    await service.update(101, NoPayload())
            case "delete":
                with pytest.raises(SEOperationNotSupportedError):
                    await service.delete(101)

        assert reader.starts(self.MODULE, operation)

    @pytest.mark.parametrize(
        ("action", "fields"),
        [
            (GithubEventAction.OPENED, {}),
            (GithubEventAction.LABELED, {"label": "studied"}),
            (GithubEventAction.MILESTONED, {"milestone": "1.2.0"}),
            (GithubEventAction.CLOSED, {"state_reason": GithubStateReason.NOT_PLANNED, "reason": "Too specific"}),
            (GithubEventAction.PUBLISHED, {"release": "1.2.0"}),
        ],
        ids=["opened", "labeled", "milestoned", "closed", "published"],
    )
    async def test_an_event_logs_one_info_line_naming_its_action(
        self,
        service: RequestStatusService,
        stage: None,
        changed_at: datetime,
        reader: LogReader,
        action: GithubEventAction,
        fields: Dict[str, Union[str, GithubStateReason]],
    ) -> None:
        """Check that recording a GitHub event writes an ``INFO`` line that names its action.

        Args:
            service (RequestStatusService): The status service under test.
            stage (None): The staged requests.
            changed_at (datetime): The time of the event.
            reader (LogReader): The reader of the captured logs.
            action (GithubEventAction): The action of the event.
            fields (Dict[str, Union[str, GithubStateReason]]): The other fields of the event.
        """
        request: Optional[int] = None if action is GithubEventAction.PUBLISHED else 103
        reader.caplog.clear()

        await service.record(GithubRequestEvent(action=action, request=request, occurred_at=changed_at, **fields))

        assert any(action.value in line for line in reader.infos(self.MODULE))

    @pytest.mark.parametrize(
        ("before", "last", "named"),
        [
            ([RequestState.PLANNED], RequestState.SHIPPED, "shipped"),
            ([RequestState.DECLINED], RequestState.STUDIED, "studied"),
            ([], RequestState.RECEIVED, "received"),
        ],
        ids=["shipped", "studied-again", "any-other"],
    )
    async def test_a_status_change_logs_one_info_line_naming_the_branch_that_tells_the_voters(
        self,
        service: RequestStatusService,
        seed: Callable,
        vote: Callable,
        change: Callable,
        reader: LogReader,
        before: List[RequestState],
        last: RequestState,
        named: str,
    ) -> None:
        """Check that a status change writes an ``INFO`` line naming the branch that tells the voters.

        Args:
            service (RequestStatusService): The status service under test.
            seed (Callable): The filer of one reported request.
            vote (Callable): The caster of one vote.
            change (Callable): The builder of one status change.
            reader (LogReader): The reader of the captured logs.
            before (List[RequestState]): The statuses reached before the change.
            last (RequestState): The status of the change tested.
            named (str): The branch the line must name.
        """
        await seed("sub-0001", 101)
        await vote(101, "Beta SA")
        for status in before:
            await service.create(self.change_of(change, status))
        reader.caplog.clear()

        await service.create(self.change_of(change, last))

        assert any(named in line for line in reader.infos(self.MODULE))

    async def test_no_message_holds_a_company_a_comment_a_reporter_or_a_title(
        self, service: RequestStatusService, stage: None, vote: Callable, reader: LogReader
    ) -> None:
        """Check that no log line holds a company, a comment, a reporter, a title or a submission id.

        Args:
            service (RequestStatusService): The status service under test.
            stage (None): The staged requests.
            vote (Callable): The caster of one vote.
            reader (LogReader): The reader of the captured logs.
        """
        company = CompanyId(value=self.ACME)
        await vote(101, "Beta SA")
        await service.add_comment(company, 101, CommentPosting(text=self.COMMENT))
        await service.rate(company, 101, RatingGiving(rating=4))
        await service.get_own(company, 101)
        await service.list(RequestStatusQuery(company=company))

        everything = reader.everything()
        for private in (self.ACME, "Beta SA", self.COMMENT, "Ada", "Export fails", "sub-0001"):
            assert private not in everything
