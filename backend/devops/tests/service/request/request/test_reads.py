from __future__ import annotations

import os
from pathlib import Path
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
from tests.service.request.request.helpers import ADVISORY_ID, SECURITY_TEXT, a_record


class TestReads:
    def references(self, page: Dict[str, JsonValue]) -> List[str]:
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
        for number in range(1, 6):
            await requests.create(a_record(f"sub-{number:04d}"))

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
        for number in range(1, 3):
            await requests.create(a_record(f"sub-{number:04d}"))

        page = await service.list(RequestFilter(limit=2))

        assert page.next_cursor is None

    async def test_the_facets_and_the_total_count_the_filtered_records(
        self, service: RequestService, requests: RequestRepository
    ) -> None:
        await requests.create(a_record("sub-0001", kind=RequestKind.BUG, company="Acme"))
        await requests.create(a_record("sub-0002", kind=RequestKind.BUG, company="Beta"))
        await requests.create(a_record("sub-0003", kind=RequestKind.FEATURE, company="Acme"))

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
        await requests.create(a_record("sub-0001", kind=RequestKind.BUG, company="Acme"))
        await requests.create(a_record("sub-0002", kind=RequestKind.BUG, company="Beta"))
        await requests.create(a_record("sub-0003", kind=RequestKind.FEATURE, company="Acme"))

        page = await service.list(RequestFilter(**filters))

        assert self.references(page.model_dump(mode="json")) == expected

    async def test_the_recently_changed_view_puts_the_last_saved_record_first(
        self, service: RequestService, requests: RequestRepository, tmp_path: Path
    ) -> None:
        for number, moment in ((1, 1_700_000_300), (2, 1_700_000_100), (3, 1_700_000_200)):
            await requests.create(a_record(f"sub-{number:04d}"))
            os.utime(tmp_path / "records" / f"sub-{number:04d}.json", (moment, moment))

        recent = await service.list(RequestFilter(view="recently-changed"))
        everything = await service.list(RequestFilter(view="all"))

        assert self.references(recent.model_dump(mode="json")) == ["sub-0001", "sub-0003", "sub-0002"]
        assert self.references(everything.model_dump(mode="json")) == ["sub-0001", "sub-0002", "sub-0003"]

    async def test_a_view_the_list_does_not_name_is_refused(self, service: RequestService) -> None:
        with pytest.raises(SEReadInvalidViewError):
            await service.list(RequestFilter(view="needs-attention"))

    @pytest.mark.parametrize("cursor", ["not-a-cursor", "!!!"])
    async def test_a_cursor_the_service_did_not_give_is_refused(
        self, service: RequestService, requests: RequestRepository, cursor: str
    ) -> None:
        await requests.create(a_record("sub-0001"))

        with pytest.raises(SEReadInvalidCursorError):
            await service.list(RequestFilter(cursor=cursor))

    @pytest.mark.parametrize("limit", [0, -1, 51])
    async def test_a_limit_outside_one_to_fifty_is_refused(self, service: RequestService, limit: int) -> None:
        with pytest.raises(SEReadInvalidLimitError):
            await service.list(RequestFilter(limit=limit))

    async def test_a_public_request_is_read_with_its_text_and_its_feature_issue(
        self, service: RequestService, requests: RequestRepository
    ) -> None:
        await requests.create(a_record("sub-0001", feature=5))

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
        await requests.create(a_record("sub-0001", security=True))

        listed = (await service.list(RequestFilter())).model_dump(mode="json")
        read = await service.get(RecordId(value="sub-0001"))

        assert read is not None
        assert listed["items"][0] == read.model_dump(mode="json")
        assert (read.private, read.issue, read.text) == (True, None, None)
        assert SECURITY_TEXT not in str(listed)
        assert ADVISORY_ID not in str(listed)
        assert ADVISORY_ID not in read.model_dump_json()

    async def test_a_request_that_does_not_exist_is_none(self, service: RequestService) -> None:
        assert await service.get(RecordId(value="sub-0009")) is None

    @pytest.mark.parametrize("reference", ["../secrets", "a/b", "x" * 65, "with space"])
    async def test_a_reference_that_cannot_name_a_request_is_none(
        self, service: RequestService, reference: str
    ) -> None:
        assert await service.get(RecordId(value=reference)) is None
