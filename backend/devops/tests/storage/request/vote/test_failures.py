from __future__ import annotations

from pathlib import Path
from typing import Callable

import pytest

from erp_devops.storage.bases.exceptions.json_lines_file_errors import (
    SEJsonLinesFileUnreadableError,
    SEJsonLinesFileUnwritableError,
)
from erp_devops.storage.request.exceptions import SERequestVoteRecordUnreadableError
from erp_devops.storage.request.vote import RequestVoteRepository
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.vote.vote import RequestVote
from tests.support.logs.log_capture import LogCapture


class TestRequestVoteFailures:
    @pytest.mark.parametrize("line", ["not json", "[]", '{"request": 7}'])
    async def test_a_damaged_vote_line_is_refused_with_its_cause(
        self, repository: RequestVoteRepository, votes_path: Path, line: str
    ) -> None:
        votes_path.write_text(line + "\n", encoding="utf-8")

        with pytest.raises(SERequestVoteRecordUnreadableError) as raised:
            await repository.list(7)

        assert raised.value.__cause__ is not None

    async def test_a_damaged_vote_line_makes_the_read_refused(
        self, repository: RequestVoteRepository, votes_path: Path
    ) -> None:
        votes_path.write_text("not json\n", encoding="utf-8")

        with pytest.raises(SERequestVoteRecordUnreadableError):
            await repository.read((7, CompanyId(value="company-secret-1")))

    async def test_a_folder_at_the_votes_path_makes_the_read_refused(
        self, repository: RequestVoteRepository, votes_path: Path
    ) -> None:
        votes_path.mkdir()

        with pytest.raises(SEJsonLinesFileUnreadableError):
            await repository.list(7)

    async def test_a_parent_that_is_a_file_makes_the_write_refused(
        self, tmp_path: Path, a_vote: Callable[..., RequestVote]
    ) -> None:
        parent = tmp_path / "parent"
        parent.write_text("not a folder", encoding="utf-8")

        with pytest.raises(SEJsonLinesFileUnwritableError):
            await RequestVoteRepository(parent / "votes.jsonl").create(a_vote())

    async def test_no_company_reaches_the_logs_of_a_damaged_vote(
        self, repository: RequestVoteRepository, votes_path: Path
    ) -> None:
        votes_path.write_text("not json with company-secret-1\n", encoding="utf-8")

        with LogCapture() as capture, pytest.raises(SERequestVoteRecordUnreadableError):
            await repository.read((7, CompanyId(value="company-secret-1")))

        assert capture.lines
        assert not capture.contains("company-secret")
