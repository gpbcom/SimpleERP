from __future__ import annotations

import base64
from typing import Optional

import pytest

from erp_devops.service.exceptions import (
    SEReadInvalidCursorError,
    SEReadInvalidLimitError,
    SEReadInvalidViewError,
    SEReadNoViewError,
)
from erp_models.schema.requests.github.read.enums import ReadView
from tests.service.bases.paged.sample_unviewed import SampleUnviewedPagedService
from tests.service.bases.sample_paged import SamplePagedService


class TestPagedService:
    def test_a_cursor_round_trips(self) -> None:
        service = SamplePagedService()
        assert service._offset_of(service._encode(25)) == 25

    def test_no_cursor_is_the_first_page(self) -> None:
        assert SamplePagedService()._offset_of(None) == 0

    @pytest.mark.parametrize(
        "cursor",
        [
            "not base64!",
            base64.urlsafe_b64encode(b"x12").decode("ascii"),
            base64.urlsafe_b64encode(b"o").decode("ascii"),
            base64.urlsafe_b64encode(b"o1234567890").decode("ascii"),
            "é",
        ],
    )
    def test_a_foreign_or_tampered_cursor_is_refused(self, cursor: str) -> None:
        with pytest.raises(SEReadInvalidCursorError):
            SamplePagedService()._offset_of(cursor)

    @pytest.mark.parametrize("limit", [1, 25, 50])
    def test_a_limit_in_range_is_accepted(self, limit: int) -> None:
        SamplePagedService()._check_limit(limit)

    @pytest.mark.parametrize("limit", [0, 51, -1, True])
    def test_a_bool_or_out_of_range_limit_is_refused(self, limit: int) -> None:
        with pytest.raises(SEReadInvalidLimitError):
            SamplePagedService()._check_limit(limit)

    def test_a_full_page_has_a_next_cursor(self) -> None:
        service = SamplePagedService()
        page = service._page([{"a": 1}, {"a": 2}], 5, 0, 2)
        assert page.total == 5
        assert page.next_cursor is not None
        assert service._offset_of(page.next_cursor) == 2

    def test_the_last_page_has_no_next_cursor(self) -> None:
        page = SamplePagedService()._page([{"a": 5}], 5, 4, 2)
        assert page.next_cursor is None
        assert page.items == [{"a": 5}]

    def test_facets_count_each_value_with_every_facet_present(self) -> None:
        service = SamplePagedService()
        assert service._facets([{"state": "open"}, {"state": "open"}, {"state": "late"}]) == {
            "state": {"open": 2, "late": 1}
        }
        assert service._facets([]) == {"state": {}}

    def test_a_filtered_page_keeps_the_matching_rows_and_counts_their_facets(self) -> None:
        rows = [{"state": "open", "n": 1}, {"state": "late", "n": 2}, {"state": "open", "n": 3}]
        page = SamplePagedService()._filtered_page(rows, {"state": "open"}, 0, 1)
        assert page.items == [{"state": "open", "n": 1}]
        assert page.total == 2
        assert page.next_cursor is not None
        assert page.facets == {"state": {"open": 2}}

    def test_a_filtered_page_without_filters_keeps_every_row(self) -> None:
        page = SamplePagedService()._filtered_page([{"state": "open"}, {"state": "late"}], {}, 0, 5)
        assert page.total == 2
        assert page.next_cursor is None

    def test_no_view_is_the_first_one(self) -> None:
        assert SamplePagedService()._view_of(None) is ReadView.ALL

    def test_a_named_view_is_read(self) -> None:
        assert SamplePagedService()._view_of(ReadView.RECENTLY_CHANGED.value) is ReadView.RECENTLY_CHANGED

    def test_an_unknown_view_is_refused(self) -> None:
        with pytest.raises(SEReadInvalidViewError):
            SamplePagedService()._view_of("nope")

    @pytest.mark.parametrize("view", [None, "all"])
    def test_a_service_with_no_views_is_refused(self, view: Optional[str]) -> None:
        with pytest.raises(SEReadNoViewError):
            SampleUnviewedPagedService()._view_of(view)
