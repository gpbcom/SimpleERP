from __future__ import annotations

import os
from pathlib import Path
from typing import Dict, List

import pytest

from erp_devops.storage.intake.intake_record_repository import IntakeRecordRepository
from tests.service.reads.helpers import ADVISORY_ID, SECURITY_TEXT, a_record, a_request_reader, error_of


class TestRequestReader:
    def references(self, page: Dict[str, object]) -> List[str]:
        items = page["items"]
        assert isinstance(items, list)
        return [item["reference"] for item in items]

    def test_no_record_gives_an_empty_page_with_every_facet_empty(self, repository: IntakeRecordRepository) -> None:
        page = (
            a_request_reader(repository)
            .list_requests(cursor=None, limit=50, view=None, filters={})
            .model_dump(mode="json")
        )

        assert page == {
            "items": [],
            "next_cursor": None,
            "total": 0,
            "facets": {"state": {}, "company": {}, "kind": {}},
        }

    def test_the_pages_follow_one_another_by_cursor_until_the_last_has_none(
        self, repository: IntakeRecordRepository
    ) -> None:
        for number in range(1, 6):
            repository.save(a_record(f"sub-{number:04d}"))
        reader = a_request_reader(repository)

        first = reader.list_requests(cursor=None, limit=2, view=None, filters={}).model_dump(mode="json")
        second = reader.list_requests(cursor=first["next_cursor"], limit=2, view=None, filters={}).model_dump(
            mode="json"
        )
        third = reader.list_requests(cursor=second["next_cursor"], limit=2, view=None, filters={}).model_dump(
            mode="json"
        )

        assert [self.references(page) for page in (first, second, third)] == [
            ["sub-0001", "sub-0002"],
            ["sub-0003", "sub-0004"],
            ["sub-0005"],
        ]
        assert isinstance(first["next_cursor"], str)
        assert third["next_cursor"] is None
        assert {first["total"], second["total"], third["total"]} == {5}

    def test_a_page_that_ends_exactly_on_the_last_record_has_no_cursor(
        self, repository: IntakeRecordRepository
    ) -> None:
        for number in range(1, 3):
            repository.save(a_record(f"sub-{number:04d}"))

        page = a_request_reader(repository).list_requests(cursor=None, limit=2, view=None, filters={})

        assert page.next_cursor is None

    def test_the_facets_and_the_total_count_the_filtered_records(self, repository: IntakeRecordRepository) -> None:
        repository.save(a_record("sub-0001", kind="bug", company="Acme"))
        repository.save(a_record("sub-0002", kind="bug", company="Beta"))
        repository.save(a_record("sub-0003", kind="feature", company="Acme"))
        reader = a_request_reader(repository)

        everything = reader.list_requests(cursor=None, limit=50, view=None, filters={}).model_dump(mode="json")
        bugs = reader.list_requests(cursor=None, limit=50, view=None, filters={"kind": "bug"}).model_dump(mode="json")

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
    def test_each_filter_keeps_only_the_matching_records(
        self, repository: IntakeRecordRepository, filters: Dict[str, str], expected: List[str]
    ) -> None:
        repository.save(a_record("sub-0001", kind="bug", company="Acme"))
        repository.save(a_record("sub-0002", kind="bug", company="Beta"))
        repository.save(a_record("sub-0003", kind="feature", company="Acme"))

        page = a_request_reader(repository).list_requests(cursor=None, limit=50, view=None, filters=filters)

        assert self.references(page.model_dump(mode="json")) == expected

    def test_the_recently_changed_view_puts_the_last_saved_record_first(
        self, repository: IntakeRecordRepository, tmp_path: Path
    ) -> None:
        for number, moment in ((1, 1_700_000_300), (2, 1_700_000_100), (3, 1_700_000_200)):
            repository.save(a_record(f"sub-{number:04d}"))
            os.utime(tmp_path / "records" / f"sub-{number:04d}.json", (moment, moment))
        reader = a_request_reader(repository)

        recent = reader.list_requests(cursor=None, limit=50, view="recently-changed", filters={})
        everything = reader.list_requests(cursor=None, limit=50, view="all", filters={})

        assert self.references(recent.model_dump(mode="json")) == ["sub-0001", "sub-0003", "sub-0002"]
        assert self.references(everything.model_dump(mode="json")) == ["sub-0001", "sub-0002", "sub-0003"]

    def test_a_view_the_list_does_not_name_is_refused(self, repository: IntakeRecordRepository) -> None:
        with pytest.raises(error_of("SEReadInvalidViewError")):
            a_request_reader(repository).list_requests(cursor=None, limit=50, view="needs-attention", filters={})

    @pytest.mark.parametrize("cursor", ["not-a-cursor", "!!!"])
    def test_a_cursor_the_service_did_not_give_is_refused(
        self, repository: IntakeRecordRepository, cursor: str
    ) -> None:
        repository.save(a_record("sub-0001"))

        with pytest.raises(error_of("SEReadInvalidCursorError")):
            a_request_reader(repository).list_requests(cursor=cursor, limit=50, view=None, filters={})

    @pytest.mark.parametrize("limit", [0, -1, 51])
    def test_a_limit_outside_one_to_fifty_is_refused(self, repository: IntakeRecordRepository, limit: int) -> None:
        with pytest.raises(error_of("SEReadInvalidLimitError")):
            a_request_reader(repository).list_requests(cursor=None, limit=limit, view=None, filters={})

    def test_a_public_request_is_listed_with_its_text_and_its_feature_issue(
        self, repository: IntakeRecordRepository
    ) -> None:
        repository.save(a_record("sub-0001", feature=5, ticket=6))

        item = a_request_reader(repository).get_request("sub-0001")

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

    def test_a_security_report_is_private_with_no_issue_and_no_text(self, repository: IntakeRecordRepository) -> None:
        repository.save(a_record("sub-0001", security=True))
        reader = a_request_reader(repository)

        listed = reader.list_requests(cursor=None, limit=50, view=None, filters={}).model_dump(mode="json")
        read = reader.get_request("sub-0001")

        assert read is not None
        assert listed["items"][0] == read.model_dump(mode="json")
        assert (read.private, read.issue, read.text) == (True, None, None)
        assert SECURITY_TEXT not in str(listed)
        assert ADVISORY_ID not in str(listed)
        assert ADVISORY_ID not in read.model_dump_json()

    def test_a_request_that_does_not_exist_is_none(self, repository: IntakeRecordRepository) -> None:
        assert a_request_reader(repository).get_request("sub-0009") is None

    def test_the_next_draft_is_the_first_request_not_filed_yet(self, repository: IntakeRecordRepository) -> None:
        repository.save(a_record("sub-0001", filed=True))
        repository.save(a_record("sub-0002", kind="feature", filed=False))
        repository.save(a_record("sub-0003", filed=False))

        draft = a_request_reader(repository).next_draft()

        assert draft is not None
        assert draft.model_dump(mode="json") == {
            "reference": "sub-0002",
            "component_label": "USER-FEATURE-REQUEST",
            "labels": ["USER-FEATURE-REQUEST", "needs-maintainer-approval"],
            "reporter": "Ada",
        }

    def test_no_draft_when_nothing_waits_or_the_only_waiting_one_is_a_security_report(
        self, repository: IntakeRecordRepository
    ) -> None:
        reader = a_request_reader(repository)
        assert reader.next_draft() is None
        repository.save(a_record("sub-0001", filed=True))
        repository.save(a_record("sub-0002", security=True, filed=False))

        assert reader.next_draft() is None
