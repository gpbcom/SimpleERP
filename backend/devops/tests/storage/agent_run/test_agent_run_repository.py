from __future__ import annotations

import asyncio
import json
from datetime import UTC, datetime
from decimal import Decimal
from pathlib import Path
from typing import List, Optional

import pytest

from erp_devops.models.runs.agent_read import AgentRead
from erp_devops.models.runs.agent_run import AgentRun
from erp_devops.models.runs.agent_write import AgentWrite
from erp_devops.models.runs.enums import ReadTarget, WriteKind
from erp_devops.storage.agent_run.agent_run_repository import AgentRunRepository
from erp_devops.storage.agent_run.exceptions import (
    SEAgentRunAlreadyStoredError,
    SEAgentRunRecordUnreadableError,
    SEAgentRunStorageError,
)
from erp_devops.storage.exceptions import SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError


def a_run(run_id: str = "run-1", request: int = 7, reads: Optional[List[AgentRead]] = None) -> AgentRun:
    return AgentRun(
        run_id=run_id,
        repository="acme/shop",
        request=request,
        workflow="triage",
        customer_ref="cust-1",
        started_at=datetime(2026, 1, 1, 10, 0, tzinfo=UTC),
        ended_at=datetime(2026, 1, 1, 10, 5, tzinfo=UTC),
        turns=3,
        input_tokens=1200,
        output_tokens=300,
        cost_usd=Decimal("0.42"),
        reads=reads or [],
        writes=[AgentWrite(kind=WriteKind.BRANCH, reference="agent/fix-7")],
    )


def a_repository(tmp_path: Path) -> AgentRunRepository:
    return AgentRunRepository(tmp_path / "runs.jsonl")


class TestAgentRunRepository:
    def test_the_refusals_are_agent_run_storage_errors(self) -> None:
        assert issubclass(SEAgentRunAlreadyStoredError, SEAgentRunStorageError)
        assert issubclass(SEAgentRunRecordUnreadableError, SEAgentRunStorageError)

    async def test_an_added_run_is_found_by_its_number(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path)
        run = a_run()

        await repository.create(run)

        assert await repository.read("run-1") == run

    async def test_an_unknown_run_is_not_found(self, tmp_path: Path) -> None:
        assert await a_repository(tmp_path).read("run-1") is None

    async def test_the_same_run_stored_twice_is_refused(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path)
        await repository.create(a_run())

        with pytest.raises(SEAgentRunAlreadyStoredError):
            await repository.create(a_run())

    async def test_a_refused_run_is_not_stored_a_second_time(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path)
        await repository.create(a_run())

        with pytest.raises(SEAgentRunAlreadyStoredError):
            await repository.create(a_run())

        assert len(await repository.list(7)) == 1

    async def test_runs_of_one_request_are_listed_in_stored_order(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path)
        for run_id in ("run-3", "run-1", "run-2"):
            await repository.create(a_run(run_id=run_id))

        assert [run.run_id for run in await repository.list(7)] == ["run-3", "run-1", "run-2"]

    async def test_only_the_runs_of_the_request_asked_are_listed(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path)
        await repository.create(a_run(run_id="run-1", request=7))
        await repository.create(a_run(run_id="run-2", request=8))

        assert [run.run_id for run in await repository.list(8)] == ["run-2"]

    async def test_a_request_without_runs_lists_none(self, tmp_path: Path) -> None:
        assert await a_repository(tmp_path).list(7) == []

    async def test_reads_and_writes_survive_a_new_repository_on_the_same_file(self, tmp_path: Path) -> None:
        reads = [AgentRead(target=ReadTarget.MASKED_COPY, reference="copy-9", customer_ref="cust-1")]
        run = a_run(reads=reads)
        await a_repository(tmp_path).create(run)

        assert await a_repository(tmp_path).read("run-1") == run

    async def test_the_stored_line_keeps_only_the_fields_of_a_run(self, tmp_path: Path) -> None:
        path = tmp_path / "runs.jsonl"
        await AgentRunRepository(path).create(a_run())

        stored = json.loads(path.read_text(encoding="utf-8").splitlines()[0])

        assert set(stored) == set(AgentRun.model_fields)

    async def test_one_line_is_stored_per_run(self, tmp_path: Path) -> None:
        path = tmp_path / "runs.jsonl"
        repository = AgentRunRepository(path)

        await repository.create(a_run(run_id="run-1"))
        await repository.create(a_run(run_id="run-2"))

        assert len(path.read_text(encoding="utf-8").splitlines()) == 2

    @pytest.mark.parametrize(
        "line",
        ["not json", "[]", '{"run_id": "run-1"}', '{"run_id": "run-1", "content": "secret"}'],
    )
    async def test_a_stored_line_that_does_not_validate_is_refused(self, tmp_path: Path, line: str) -> None:
        path = tmp_path / "runs.jsonl"
        path.write_text(line + "\n", encoding="utf-8")

        with pytest.raises(SEAgentRunRecordUnreadableError):
            await AgentRunRepository(path).read("run-1")

    async def test_the_parent_folders_of_the_file_are_created(self, tmp_path: Path) -> None:
        path = tmp_path / "a" / "b" / "runs.jsonl"

        await AgentRunRepository(path).create(a_run())

        assert len(path.read_text(encoding="utf-8").splitlines()) == 1

    async def test_each_line_ends_with_one_newline_and_the_earlier_lines_are_kept(self, tmp_path: Path) -> None:
        path = tmp_path / "runs.jsonl"
        repository = AgentRunRepository(path)
        await repository.create(a_run(run_id="run-1"))
        first = path.read_bytes()

        await repository.create(a_run(run_id="run-2"))

        assert path.read_bytes().startswith(first)
        assert path.read_bytes().endswith(b"\n")

    async def test_text_is_stored_in_utf8(self, tmp_path: Path) -> None:
        path = tmp_path / "runs.jsonl"
        run = a_run(reads=[AgentRead(target=ReadTarget.REPOSITORY, reference="caf\u00e9.py")])

        await AgentRunRepository(path).create(run)

        assert await AgentRunRepository(path).read("run-1") == run

    async def test_empty_lines_are_left_out_when_reading(self, tmp_path: Path) -> None:
        path = tmp_path / "runs.jsonl"
        await AgentRunRepository(path).create(a_run())
        path.write_text("\n\n" + path.read_text(encoding="utf-8") + "\n", encoding="utf-8")

        assert len(await AgentRunRepository(path).list(7)) == 1

    async def test_a_parent_that_is_a_file_makes_the_write_refused(self, tmp_path: Path) -> None:
        parent = tmp_path / "parent"
        parent.write_text("not a folder", encoding="utf-8")

        with pytest.raises(SEJsonLinesFileUnwritableError):
            await AgentRunRepository(parent / "runs.jsonl").create(a_run())

    async def test_a_folder_at_the_path_makes_the_write_refused(self, tmp_path: Path) -> None:
        path = tmp_path / "runs.jsonl"
        path.mkdir()

        with pytest.raises((SEJsonLinesFileUnwritableError, SEJsonLinesFileUnreadableError)):
            await AgentRunRepository(path).create(a_run())

    async def test_a_folder_at_the_path_makes_the_read_refused(self, tmp_path: Path) -> None:
        path = tmp_path / "runs.jsonl"
        path.mkdir()

        with pytest.raises(SEJsonLinesFileUnreadableError):
            await AgentRunRepository(path).read("run-1")

    async def test_a_file_that_is_not_utf8_makes_the_read_refused(self, tmp_path: Path) -> None:
        path = tmp_path / "runs.jsonl"
        path.write_bytes(b"\xff\xfe\xfa\n")

        with pytest.raises(SEJsonLinesFileUnreadableError):
            await AgentRunRepository(path).read("run-1")

    async def test_a_run_holding_a_line_break_is_refused(self, tmp_path: Path) -> None:
        repository = AgentRunRepository(tmp_path / "runs.jsonl")

        with pytest.raises(SEJsonLinesFileUnwritableError):
            await asyncio.to_thread(repository._append, "a\nb")

    async def test_every_run_is_listed_in_stored_order(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path)
        await repository.create(a_run("run-1", request=1))
        await repository.create(a_run("run-2", request=2))

        assert [run.run_id for run in await repository.list_all()] == ["run-1", "run-2"]

    async def test_no_run_lists_as_empty(self, tmp_path: Path) -> None:
        assert await a_repository(tmp_path).list_all() == []
