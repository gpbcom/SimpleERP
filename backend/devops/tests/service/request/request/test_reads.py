from __future__ import annotations

from typing import Dict, List

import pytest
from pydantic import JsonValue

from erp_devops.service.exceptions import (
    SEReadInvalidCursorError,
    SEReadInvalidLimitError,
    SEReadInvalidViewError,
)
from erp_devops.service.request.request import RequestService
from erp_devops.storage.request.request import RequestRepository
from erp_models.ids.record_id import RecordId
from erp_models.records.request.enums import RequestKind, RequestState
from erp_models.schema.requests.request.request.filter import RequestFilter
from tests.service.request.request.helpers import ADVISORY_ID, SECURITY_TEXT, a_record, store
from tests.support.postgres.statement_counter import StatementCounter


class TestReads:
    """The tests of the reads of the request service: the list, its pages and facets, and one request."""

    def references(self, page: Dict[str, JsonValue]) -> List[str]:
        """Collect the references of the items of a page.

        Args:
            page (Dict[str, JsonValue]): The page as a dictionary.

        Returns:
            List[str]: The references, in the order of the page.
        """
        items = page["items"]
        assert isinstance(items, list)
        found: List[str] = []
        for item in items:
            assert isinstance(item, dict)
            value = item["reference"]
            assert isinstance(value, str)
            found.append(value)
        return found

    async def test_no_record_gives_an_empty_page_with_every_facet_empty(self, service: RequestService) -> None:
        """Check that with no record the list is an empty page with no cursor, a zero total and empty facets.

        Args:
            service (RequestService): The request service under test.
        """
        page = await service.list(RequestFilter())

        assert page.model_dump(mode="json") == {
            "items": [],
            "next_cursor": None,
            "total": 0,
            "facets": {"state": {}, "company": {}, "kind": {}},
        }

    async def test_the_pages_follow_one_another_by_cursor_until_the_last_has_none(
        self, service: RequestService, requests: RequestRepository
    ) -> None:
        """Check that five records read two by two give three pages in order, the last with no cursor.

        Args:
            service (RequestService): The request service under test.
            requests (RequestRepository): The repository of the requests.
        """
        for number in range(1, 6):
            await store(requests, a_record(f"sub-{number:04d}"))

        first = (await service.list(RequestFilter(limit=2))).model_dump(mode="json")
        second = (await service.list(RequestFilter(cursor=first["next_cursor"], limit=2))).model_dump(mode="json")
        third = (await service.list(RequestFilter(cursor=second["next_cursor"], limit=2))).model_dump(mode="json")

        assert [self.references(page) for page in (first, second, third)] == [
            ["sub-0001", "sub-0002"],
            ["sub-0003", "sub-0004"],
            ["sub-0005"],
        ]
        assert isinstance(first["next_cursor"], str)
        assert third["next_cursor"] is None
        assert {first["total"], second["total"], third["total"]} == {5}

    async def test_a_page_that_ends_exactly_on_the_last_record_has_no_cursor(
        self, service: RequestService, requests: RequestRepository
    ) -> None:
        """Check that a page ending exactly on the last record has no next cursor.

        Args:
            service (RequestService): The request service under test.
            requests (RequestRepository): The repository of the requests.
        """
        for number in range(1, 3):
            await store(requests, a_record(f"sub-{number:04d}"))

        page = await service.list(RequestFilter(limit=2))

        assert page.next_cursor is None

    async def test_the_facets_and_the_total_count_the_filtered_records(
        self, service: RequestService, requests: RequestRepository
    ) -> None:
        """Check that the facets count the records by state, company and kind, and a kind filter narrows them.

        Args:
            service (RequestService): The request service under test.
            requests (RequestRepository): The repository of the requests.
        """
        await store(requests, a_record("sub-0001", kind=RequestKind.BUG, company="Acme"))
        await store(requests, a_record("sub-0002", kind=RequestKind.BUG, company="Beta"))
        await store(requests, a_record("sub-0003", kind=RequestKind.FEATURE, company="Acme"))

        everything = (await service.list(RequestFilter())).model_dump(mode="json")
        bugs = (await service.list(RequestFilter(kind="bug"))).model_dump(mode="json")

        assert everything["facets"] == {
            "state": {"Active": 3},
            "company": {"Acme": 2, "Beta": 1},
            "kind": {"bug": 2, "feature": 1},
        }
        assert bugs["total"] == 2
        assert self.references(bugs) == ["sub-0001", "sub-0002"]
        assert bugs["facets"]["kind"] == {"bug": 2}

    @pytest.mark.parametrize(
        ("filters", "expected"),
        [
            ({"company": "Acme"}, ["sub-0001", "sub-0003"]),
            ({"kind": "feature"}, ["sub-0003"]),
            ({"state": "Active"}, ["sub-0001", "sub-0002", "sub-0003"]),
            ({"state": "Closed"}, []),
            ({"company": "Acme", "kind": "bug"}, ["sub-0001"]),
        ],
    )
    async def test_each_filter_keeps_only_the_matching_records(
        self, service: RequestService, requests: RequestRepository, filters: Dict[str, str], expected: List[str]
    ) -> None:
        """Check that each filter, alone or combined, returns only the matching references.

        Args:
            service (RequestService): The request service under test.
            requests (RequestRepository): The repository of the requests.
            filters (Dict[str, str]): The filters of the list.
            expected (List[str]): The references expected.
        """
        await store(requests, a_record("sub-0001", kind=RequestKind.BUG, company="Acme"))
        await store(requests, a_record("sub-0002", kind=RequestKind.BUG, company="Beta"))
        await store(requests, a_record("sub-0003", kind=RequestKind.FEATURE, company="Acme"))

        page = await service.list(RequestFilter(**filters))

        assert self.references(page.model_dump(mode="json")) == expected

    async def test_the_recently_changed_view_puts_the_last_saved_record_first(
        self, service: RequestService, requests: RequestRepository
    ) -> None:
        """Check that ``recently-changed`` lists the last saved record first and ``all`` keeps the creation order.

        Args:
            service (RequestService): The request service under test.
            requests (RequestRepository): The repository of the requests.
        """
        for number in (1, 2, 3):
            await store(requests, a_record(f"sub-{number:04d}"))
        for number in (2, 3, 1):
            await requests.update(RecordId(value=f"sub-{number:04d}"), a_record(f"sub-{number:04d}", feature=number))

        recent = await service.list(RequestFilter(view="recently-changed"))
        everything = await service.list(RequestFilter(view="all"))

        assert self.references(recent.model_dump(mode="json")) == ["sub-0001", "sub-0003", "sub-0002"]
        assert self.references(everything.model_dump(mode="json")) == ["sub-0001", "sub-0002", "sub-0003"]

    async def test_a_page_with_its_total_and_its_facets_takes_the_same_statements_for_3_and_30_records(
        self, service: RequestService, requests: RequestRepository, statements: StatementCounter
    ) -> None:
        """Check that a page with its total and its facets runs as many statements for 30 records as for 3.

        Args:
            service (RequestService): The request service under test.
            requests (RequestRepository): The repository of the requests.
            statements (StatementCounter): The counter of the statements run.
        """
        for number in range(1, 4):
            await store(requests, a_record(f"sub-{number:04d}"))
        statements.reset()
        await service.list(RequestFilter(limit=2))
        few = statements.count

        for number in range(4, 31):
            await store(requests, a_record(f"sub-{number:04d}"))
        statements.reset()
        await service.list(RequestFilter(limit=2))
        many = statements.count

        assert few >= 1
        assert many == few

    async def test_a_view_the_list_does_not_name_is_refused(self, service: RequestService) -> None:
        """Check that a view the list does not know raises ``SEReadInvalidViewError``.

        Args:
            service (RequestService): The request service under test.
        """
        with pytest.raises(SEReadInvalidViewError):
            await service.list(RequestFilter(view="needs-attention"))

    @pytest.mark.parametrize("cursor", ["not-a-cursor", "!!!"])
    async def test_a_cursor_the_service_did_not_give_is_refused(
        self, service: RequestService, requests: RequestRepository, cursor: str
    ) -> None:
        """Check that a cursor that is not one of the service raises ``SEReadInvalidCursorError``.

        Args:
            service (RequestService): The request service under test.
            requests (RequestRepository): The repository of the requests.
            cursor (str): The cursor sent.
        """
        await store(requests, a_record("sub-0001"))

        with pytest.raises(SEReadInvalidCursorError):
            await service.list(RequestFilter(cursor=cursor))

    @pytest.mark.parametrize("limit", [0, -1, 51])
    async def test_a_limit_outside_one_to_fifty_is_refused(self, service: RequestService, limit: int) -> None:
        """Check that a limit of 0, -1 or 51 raises ``SEReadInvalidLimitError``.

        Args:
            service (RequestService): The request service under test.
            limit (int): The limit sent.
        """
        with pytest.raises(SEReadInvalidLimitError):
            await service.list(RequestFilter(limit=limit))

    async def test_a_public_request_is_read_with_its_text_and_its_feature_issue(
        self, service: RequestService, requests: RequestRepository
    ) -> None:
        """Check that a public request is read with its text, its feature issue number and its ``received`` status.

        Args:
            service (RequestService): The request service under test.
            requests (RequestRepository): The repository of the requests.
        """
        await store(requests, a_record("sub-0001", feature=5))

        item = await service.get(RecordId(value="sub-0001"))

        assert item is not None
        assert item.model_dump(mode="json") == {
            "reference": "sub-0001",
            "company": "Acme",
            "reporter": "Ada",
            "kind": "bug",
            "text": "The total is wrong.",
            "status": "received",
            "state": "Active",
            "private": False,
            "issue": 5,
            "examples": [],
            "case_state": None,
        }
        assert item.status == RequestState.RECEIVED

    async def test_a_security_report_is_private_with_no_issue_and_no_text(
        self, service: RequestService, requests: RequestRepository
    ) -> None:
        """Check that a security report reads as private with no issue and no text, and none of it leaks.

        Args:
            service (RequestService): The request service under test.
            requests (RequestRepository): The repository of the requests.
        """
        await store(requests, a_record("sub-0001", security=True))

        listed = (await service.list(RequestFilter())).model_dump(mode="json")
        read = await service.get(RecordId(value="sub-0001"))

        assert read is not None
        assert listed["items"][0] == read.model_dump(mode="json")
        assert (read.private, read.issue, read.text) == (True, None, None)
        assert SECURITY_TEXT not in str(listed)
        assert ADVISORY_ID not in str(listed)
        assert ADVISORY_ID not in read.model_dump_json()

    async def test_a_request_that_does_not_exist_is_none(self, service: RequestService) -> None:
        """Check that reading an unknown request gives ``None``.

        Args:
            service (RequestService): The request service under test.
        """
        assert await service.get(RecordId(value="sub-0009")) is None

    @pytest.mark.parametrize("reference", ["../secrets", "a/b", "x" * 65, "with space"])
    async def test_a_reference_that_names_no_request_is_none(self, service: RequestService, reference: str) -> None:
        """Check that a malformed reference such as a path or a text with a space gives ``None``.

        Args:
            service (RequestService): The request service under test.
            reference (str): The reference read.
        """
        assert await service.get(RecordId(value=reference)) is None
