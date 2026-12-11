from __future__ import annotations

from base64 import b64encode
from datetime import datetime
from typing import Callable, Dict, List

import pytest
from pydantic import JsonValue

from erp_devops.service.exceptions import SEReadInvalidCursorError, SEReadNotFoundError
from erp_devops.service.request.status import RequestStatusService
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.enums import RequestState
from erp_models.schema.requests.github.read.enums import ReadView
from erp_models.schema.requests.request.intake.enums import IntakeRoute
from erp_models.schema.requests.request.status.query import RequestStatusQuery
from tests.support.triage.fixed_clock import FixedClock


class TestReads:
    """The tests of the reads of the request status service: the list of a company, one request and the notices."""

    def column(self, items: List[Dict[str, JsonValue]], name: str) -> List[JsonValue]:
        """Read one column of the items of a page.

        Args:
            items (List[Dict[str, JsonValue]]): The items of the page.
            name (str): The column read.

        Returns:
            List[JsonValue]: The value of the column for each item.
        """
        return [item[name] for item in items]

    def test_the_cursor_is_the_base_64_of_its_prefix_and_an_offset(self) -> None:
        """Check that the cursor prefix is ``o`` and its pattern accepts a short offset but not ten digits."""
        assert RequestStatusService.CURSOR_PREFIX == "o"
        assert RequestStatusService.CURSOR_PATTERN.fullmatch("o12")
        assert not RequestStatusService.CURSOR_PATTERN.fullmatch("o1234567890")

    async def test_a_customer_lists_only_its_own_requests_with_their_last_status(
        self, service: RequestStatusService, seed: Callable, change: Callable, changed_at: datetime
    ) -> None:
        """Check that a company lists only its own requests with their last status, and ``received`` when unchanged.

        Args:
            service (RequestStatusService): The status service under test.
            seed (Callable): The filer of one reported request.
            change (Callable): The builder of one status change.
            changed_at (datetime): The time of the changes.
        """
        await seed("sub-0003", 103)
        await seed("sub-0002", 102, company="Beta SA")
        await seed("sub-0001", 101)
        await service.create(change(101, RequestState.PLANNED, release="1.2.0"))
        await service.create(change(102, RequestState.STUDIED))

        page = await service.list(RequestStatusQuery(company=CompanyId(value="Acme SARL")))

        assert page.total == 2
        assert page.next_cursor is None
        assert page.items == [
            {
                "reference": "sub-0001",
                "request": 101,
                "kind": "bug",
                "status": "planned",
                "state": "planned",
                "release": "1.2.0",
                "reason": None,
                "changed_at": changed_at.isoformat().replace("+00:00", "Z"),
            },
            {
                "reference": "sub-0003",
                "request": 103,
                "kind": "bug",
                "status": "received",
                "state": "received",
                "release": None,
                "reason": None,
                "changed_at": None,
            },
        ]

    async def test_a_declined_request_lists_its_reason(
        self, service: RequestStatusService, seed: Callable, change: Callable
    ) -> None:
        """Check that a declined request is listed with its reason.

        Args:
            service (RequestStatusService): The status service under test.
            seed (Callable): The filer of one reported request.
            change (Callable): The builder of one status change.
        """
        await seed("sub-0001", 101)
        await service.create(change(101, RequestState.DECLINED, reason="Out of scope."))

        page = await service.list(RequestStatusQuery(company=CompanyId(value="Acme SARL")))

        assert self.column(page.items, "status") == ["declined"]
        assert self.column(page.items, "reason") == ["Out of scope."]

    async def test_only_the_recently_changed_view_puts_a_changed_status_first(
        self, service: RequestStatusService, seed: Callable, change: Callable
    ) -> None:
        """Check that a changed status moves its request first in the recently changed view, not in the default one.

        Args:
            service (RequestStatusService): The status service under test.
            seed (Callable): The filer of one reported request.
            change (Callable): The builder of one status change.
        """
        await seed("sub-0001", 101)
        await seed("sub-0003", 103)
        await seed("sub-0002", 102)
        await service.create(change(101, RequestState.DECLINED, reason="Out of scope."))
        company = CompanyId(value="Acme SARL")

        reported = await service.list(RequestStatusQuery(company=company))
        changed = await service.list(RequestStatusQuery(company=company, view=ReadView.RECENTLY_CHANGED.value))

        assert self.column(reported.items, "reference") == ["sub-0002", "sub-0003", "sub-0001"]
        assert self.column(changed.items, "reference") == ["sub-0001", "sub-0002", "sub-0003"]

    @pytest.mark.parametrize("route", [IntakeRoute.PRIVATE_ADVISORY, IntakeRoute.PERSON])
    async def test_a_record_of_a_private_route_is_never_listed(
        self, service: RequestStatusService, seed: Callable, route: IntakeRoute
    ) -> None:
        """Check that a request filed through a private or person route is not listed and not counted.

        Args:
            service (RequestStatusService): The status service under test.
            seed (Callable): The filer of one reported request.
            route (IntakeRoute): The route of the intake.
        """
        await seed("sub-0001", 101)
        await seed("sub-0002", 102, route=route)

        page = await service.list(RequestStatusQuery(company=CompanyId(value="Acme SARL")))

        assert self.column(page.items, "reference") == ["sub-0001"]
        assert page.total == 1

    async def test_the_pages_follow_one_another_by_cursor_until_the_last_has_none(
        self, service: RequestStatusService, seed: Callable
    ) -> None:
        """Check that five requests read two by two give three pages with base 64 cursors, the last having none.

        Args:
            service (RequestStatusService): The status service under test.
            seed (Callable): The filer of one reported request.
        """
        for number in range(1, 6):
            await seed(f"sub-{number:04d}", 100 + number + number)

        first = await service.list(RequestStatusQuery(company=CompanyId(value="Acme SARL"), limit=2))
        second = await service.list(
            RequestStatusQuery(company=CompanyId(value="Acme SARL"), limit=2, cursor=first.next_cursor)
        )
        third = await service.list(
            RequestStatusQuery(company=CompanyId(value="Acme SARL"), limit=2, cursor=second.next_cursor)
        )

        assert first.next_cursor == b64encode(b"o2").decode("ascii")
        assert second.next_cursor == b64encode(b"o4").decode("ascii")
        assert third.next_cursor is None
        assert [len(page.items) for page in (first, second, third)] == [2, 2, 1]
        assert {page.total for page in (first, second, third)} == {5}
        assert self.column(first.items + second.items + third.items, "reference") == [
            f"sub-{number:04d}" for number in (5, 4, 3, 2, 1)
        ]

    async def test_a_page_that_ends_on_the_last_record_has_no_cursor(
        self, service: RequestStatusService, seed: Callable
    ) -> None:
        """Check that a page ending exactly on the last record has no cursor.

        Args:
            service (RequestStatusService): The status service under test.
            seed (Callable): The filer of one reported request.
        """
        await seed("sub-0001", 101)
        await seed("sub-0002", 102)

        page = await service.list(RequestStatusQuery(company=CompanyId(value="Acme SARL"), limit=2))

        assert page.next_cursor is None

    @pytest.mark.parametrize(
        "raw",
        [b"x2", b"o", b"o-1", b"o1.5", b"o1234567890", b"2", b"o 2"],
    )
    async def test_a_cursor_that_is_not_the_one_of_the_service_is_refused(
        self, service: RequestStatusService, raw: bytes
    ) -> None:
        """Check that a base 64 cursor of the wrong shape raises ``SEReadInvalidCursorError``.

        Args:
            service (RequestStatusService): The status service under test.
            raw (bytes): The decoded cursor sent.
        """
        with pytest.raises(SEReadInvalidCursorError):
            await service.list(
                RequestStatusQuery(company=CompanyId(value="Acme SARL"), cursor=b64encode(raw).decode("ascii"))
            )

    @pytest.mark.parametrize("cursor", ["not base 64 !", "@@@@"])
    async def test_a_cursor_that_is_not_base_64_is_refused(self, service: RequestStatusService, cursor: str) -> None:
        """Check that a cursor that is not base 64 raises ``SEReadInvalidCursorError``.

        Args:
            service (RequestStatusService): The status service under test.
            cursor (str): The cursor sent.
        """
        with pytest.raises(SEReadInvalidCursorError):
            await service.list(RequestStatusQuery(company=CompanyId(value="Acme SARL"), cursor=cursor))

    async def test_a_customer_reads_the_status_of_its_own_request(
        self, service: RequestStatusService, seed: Callable, change: Callable
    ) -> None:
        """Check that a company reads the reference, request, status and release of its own request.

        Args:
            service (RequestStatusService): The status service under test.
            seed (Callable): The filer of one reported request.
            change (Callable): The builder of one status change.
        """
        await seed("sub-0001", 101)
        await service.create(change(101, RequestState.PLANNED, release="1.2.0"))

        item = await service.get_own(CompanyId(value="Acme SARL"), 101)

        assert (str(item.reference), item.request, item.status, item.release) == (
            "sub-0001",
            101,
            RequestState.PLANNED,
            "1.2.0",
        )

    async def test_a_request_without_a_change_reads_as_received(
        self, service: RequestStatusService, seed: Callable
    ) -> None:
        """Check that a request with no change reads as ``received`` with no change time.

        Args:
            service (RequestStatusService): The status service under test.
            seed (Callable): The filer of one reported request.
        """
        await seed("sub-0001", 101)

        item = await service.get_own(CompanyId(value="Acme SARL"), 101)

        assert item.status is RequestState.RECEIVED
        assert item.changed_at is None

    @pytest.mark.parametrize(("company", "number"), [("Beta SA", 101), ("Acme SARL", 999)])
    async def test_the_request_of_another_company_and_an_unknown_request_are_not_found(
        self, service: RequestStatusService, seed: Callable, company: str, number: int
    ) -> None:
        """Check that reading a request of another company, or an unknown one, raises ``SEReadNotFoundError``.

        Args:
            service (RequestStatusService): The status service under test.
            seed (Callable): The filer of one reported request.
            company (str): The company that reads.
            number (int): The request read.
        """
        await seed("sub-0001", 101)

        with pytest.raises(SEReadNotFoundError):
            await service.get_own(CompanyId(value=company), number)

    @pytest.mark.parametrize("route", [IntakeRoute.PRIVATE_ADVISORY, IntakeRoute.PERSON])
    async def test_a_request_of_a_private_route_is_not_found(
        self, service: RequestStatusService, seed: Callable, route: IntakeRoute
    ) -> None:
        """Check that reading a request filed through a private or person route raises ``SEReadNotFoundError``.

        Args:
            service (RequestStatusService): The status service under test.
            seed (Callable): The filer of one reported request.
            route (IntakeRoute): The route of the intake.
        """
        await seed("sub-0001", 101, route=route)

        with pytest.raises(SEReadNotFoundError):
            await service.get_own(CompanyId(value="Acme SARL"), 101)

    async def test_the_app_notices_of_a_company_come_newest_first(
        self, service: RequestStatusService, seed: Callable, change: Callable, clock: FixedClock, now: datetime
    ) -> None:
        """Check that the app notices of a company are only its own, on the app channel, newest first.

        Args:
            service (RequestStatusService): The status service under test.
            seed (Callable): The filer of one reported request.
            change (Callable): The builder of one status change.
            clock (FixedClock): The clock the service reads.
            now (datetime): The current time of the test.
        """
        await seed("sub-0001", 101)
        await seed("sub-0002", 102)
        await seed("sub-0003", 103, company="Beta SA")
        await service.create(change(101, RequestState.STUDIED))
        clock.moment = now.replace(hour=15)
        await service.create(change(102, RequestState.STUDIED))
        await service.create(change(103, RequestState.STUDIED))

        page = await service.list_notices(RequestStatusQuery(company=CompanyId(value="Acme SARL")))

        assert page.total == 2
        assert self.column(page.items, "request") == [102, 101]
        assert set(self.column(page.items, "channel")) == {"app"}
        assert set(self.column(page.items, "company")) == {"Acme SARL"}

    async def test_the_notices_page_by_cursor(
        self, service: RequestStatusService, seed: Callable, change: Callable
    ) -> None:
        """Check that the notices are read two by two, with a cursor on the first page and none on the last.

        Args:
            service (RequestStatusService): The status service under test.
            seed (Callable): The filer of one reported request.
            change (Callable): The builder of one status change.
        """
        for number in range(1, 4):
            await seed(f"sub-{number:04d}", 100 + number)
            await service.create(change(100 + number, RequestState.STUDIED))

        first = await service.list_notices(RequestStatusQuery(company=CompanyId(value="Acme SARL"), limit=2))
        second = await service.list_notices(
            RequestStatusQuery(company=CompanyId(value="Acme SARL"), limit=2, cursor=first.next_cursor)
        )

        assert (len(first.items), first.next_cursor == b64encode(b"o2").decode("ascii")) == (2, True)
        assert len(second.items) == 1
        assert second.next_cursor is None
        assert first.total == second.total == 3

    async def test_a_bad_cursor_on_the_notices_is_refused(self, service: RequestStatusService) -> None:
        """Check that a bad cursor on the notices raises ``SEReadInvalidCursorError``.

        Args:
            service (RequestStatusService): The status service under test.
        """
        with pytest.raises(SEReadInvalidCursorError):
            await service.list_notices(RequestStatusQuery(company=CompanyId(value="Acme SARL"), cursor="@@@@"))
