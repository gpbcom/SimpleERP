from __future__ import annotations

from pathlib import Path
from typing import Callable

import pytest

from erp_devops.storage.bases.exceptions.json_lines_file_errors import (
    SEJsonLinesFileUnreadableError,
    SEJsonLinesFileUnwritableError,
)
from erp_devops.storage.request.exceptions import (
    SERequestNoticeRecordUnreadableError,
    SERequestStatusRecordUnreadableError,
    SERequestWebhookRecordUnreadableError,
)
from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.notice.enums import NoticeChannel
from erp_models.records.request.status import RequestStatus
from tests.support.logs.log_capture import LogCapture


class TestRequestStatusFailures:
    @pytest.mark.parametrize("line", ["not json", "[]", '{"request": 7}'])
    async def test_a_damaged_status_line_is_refused_with_its_cause(
        self, repository: RequestStatusRepository, statuses_path: Path, line: str
    ) -> None:
        statuses_path.write_text(line + "\n", encoding="utf-8")

        with pytest.raises(SERequestStatusRecordUnreadableError) as raised:
            await repository.read(7)

        assert raised.value.__cause__ is not None

    async def test_a_damaged_status_line_makes_the_latest_listing_refused(
        self, repository: RequestStatusRepository, statuses_path: Path
    ) -> None:
        statuses_path.write_text("not json\n", encoding="utf-8")

        with pytest.raises(SERequestStatusRecordUnreadableError):
            await repository.list_latest()

    async def test_a_damaged_notice_line_is_refused(
        self, repository: RequestStatusRepository, notices_path: Path
    ) -> None:
        notices_path.write_text('{"request": 7}\n', encoding="utf-8")

        with pytest.raises(SERequestNoticeRecordUnreadableError):
            await repository.list_notices(CompanyId(value="company-secret-1"), NoticeChannel.APP)

    async def test_a_damaged_webhook_line_is_refused(
        self, repository: RequestStatusRepository, webhooks_path: Path
    ) -> None:
        webhooks_path.write_text("not json\n", encoding="utf-8")

        with pytest.raises(SERequestWebhookRecordUnreadableError):
            await repository.list_webhooks(7)

    async def test_a_folder_at_the_statuses_path_makes_the_read_refused(
        self, repository: RequestStatusRepository, statuses_path: Path
    ) -> None:
        statuses_path.mkdir()

        with pytest.raises(SEJsonLinesFileUnreadableError):
            await repository.list(7)

    async def test_a_parent_that_is_a_file_makes_the_write_refused(
        self, tmp_path: Path, a_status: Callable[..., RequestStatus]
    ) -> None:
        parent = tmp_path / "parent"
        parent.write_text("not a folder", encoding="utf-8")
        repository = RequestStatusRepository(parent / "s.jsonl", parent / "n.jsonl", parent / "w.jsonl")

        with pytest.raises(SEJsonLinesFileUnwritableError):
            await repository.create(a_status())

    async def test_no_company_or_reporter_reaches_the_logs_of_a_damaged_notice(
        self, repository: RequestStatusRepository, notices_path: Path
    ) -> None:
        notices_path.write_text("not json with company-secret-1 reporter-secret-1\n", encoding="utf-8")

        with LogCapture() as capture, pytest.raises(SERequestNoticeRecordUnreadableError):
            await repository.list_notices(CompanyId(value="company-secret-1"), NoticeChannel.APP)

        assert capture.lines
        assert not capture.contains("company-secret")
        assert not capture.contains("reporter-secret")
