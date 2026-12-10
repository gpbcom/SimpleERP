from __future__ import annotations

import asyncio
import json
import logging
from datetime import UTC, datetime
from decimal import Decimal
from pathlib import Path
from typing import List, Optional

import pytest

from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.agent.exceptions import (
    SEDevOpsAgentRunAlreadyStoredError,
    SEDevOpsAgentRunRecordUnreadableError,
    SEDevOpsAgentRunStorageError,
)
from erp_devops.storage.bases.exceptions.json_lines_file_errors import (
    SEJsonLinesFileUnreadableError,
    SEJsonLinesFileUnwritableError,
)
from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.run.enums import ReadTarget, WriteKind
from erp_models.records.agent.devops_agent.run.read import DevOpsAgentRead
from erp_models.records.agent.devops_agent.run.run import DevOpsAgentRun
from erp_models.records.agent.devops_agent.run.write import DevOpsAgentWrite


def a_run(run_id: str = "run-1", request: int = 7, reads: Optional[List[DevOpsAgentRead]] = None) -> DevOpsAgentRun:
    return DevOpsAgentRun(
        run_id=RecordId(value=run_id),
        repository="acme/shop",
        request=request,
        workflow="triage",
        customer_ref=RecordId(value="cust-1"),
        started_at=datetime(2026, 1, 1, 10, 0, tzinfo=UTC),
        ended_at=datetime(2026, 1, 1, 10, 5, tzinfo=UTC),
        turns=3,
        input_tokens=1200,
        output_tokens=300,
        cost_usd=Decimal("0.42"),
        reads=reads or [],
        writes=[DevOpsAgentWrite(kind=WriteKind.BRANCH, reference="agent/fix-7")],
    )


def a_repository(tmp_path: Path) -> DevOpsAgentRepository:
    return DevOpsAgentRepository(tmp_path / "runs.jsonl", tmp_path / "rights.jsonl")


class TestDevOpsAgentRunRecords:
    def test_the_refusals_are_agent_run_storage_errors(self) -> None:
        assert issubclass(SEDevOpsAgentRunAlreadyStoredError, SEDevOpsAgentRunStorageError)
        assert issubclass(SEDevOpsAgentRunRecordUnreadableError, SEDevOpsAgentRunStorageError)

    async def test_an_added_run_is_found_by_its_number(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path)
        run = a_run()

        await repository.create(run)

        assert await repository.read(RecordId(value="run-1")) == run

    async def test_an_unknown_run_is_not_found(self, tmp_path: Path) -> None:
        assert await a_repository(tmp_path).read(RecordId(value="run-1")) is None

    async def test_the_same_run_stored_twice_is_refused(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path)
        await repository.create(a_run())

        with pytest.raises(SEDevOpsAgentRunAlreadyStoredError):
            await repository.create(a_run())

    async def test_a_refused_run_is_not_stored_a_second_time(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path)
        await repository.create(a_run())

        with pytest.raises(SEDevOpsAgentRunAlreadyStoredError):
            await repository.create(a_run())

        assert len(await repository.list(7)) == 1

    async def test_runs_of_one_request_are_listed_in_stored_order(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path)
        for run_id in ("run-3", "run-1", "run-2"):
            await repository.create(a_run(run_id=run_id))

        assert [run.run_id.value for run in await repository.list(7)] == ["run-3", "run-1", "run-2"]

    async def test_only_the_runs_of_the_request_asked_are_listed(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path)
        await repository.create(a_run(run_id="run-1", request=7))
        await repository.create(a_run(run_id="run-2", request=8))

        assert [run.run_id.value for run in await repository.list(8)] == ["run-2"]

    async def test_a_request_without_runs_lists_none(self, tmp_path: Path) -> None:
        assert await a_repository(tmp_path).list(7) == []

    async def test_reads_and_writes_survive_a_new_repository_on_the_same_file(self, tmp_path: Path) -> None:
        reads = [
            DevOpsAgentRead(target=ReadTarget.MASKED_COPY, reference="copy-9", customer_ref=RecordId(value="cust-1"))
        ]
        run = a_run(reads=reads)
        await a_repository(tmp_path).create(run)

        assert await a_repository(tmp_path).read(RecordId(value="run-1")) == run

    async def test_the_stored_line_keeps_only_the_fields_of_a_run(self, tmp_path: Path) -> None:
        path = tmp_path / "runs.jsonl"
        await DevOpsAgentRepository(path, path.with_name("rights.jsonl")).create(a_run())

        stored = json.loads(path.read_text(encoding="utf-8").splitlines()[0])

        assert set(stored) == set(DevOpsAgentRun.model_fields)

    async def test_one_line_is_stored_per_run(self, tmp_path: Path) -> None:
        path = tmp_path / "runs.jsonl"
        repository = DevOpsAgentRepository(path, path.with_name("rights.jsonl"))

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

        with pytest.raises(SEDevOpsAgentRunRecordUnreadableError):
            await DevOpsAgentRepository(path, path.with_name("rights.jsonl")).read(RecordId(value="run-1"))

    async def test_the_parent_folders_of_the_file_are_created(self, tmp_path: Path) -> None:
        path = tmp_path / "a" / "b" / "runs.jsonl"

        await DevOpsAgentRepository(path, path.with_name("rights.jsonl")).create(a_run())

        assert len(path.read_text(encoding="utf-8").splitlines()) == 1

    async def test_each_line_ends_with_one_newline_and_the_earlier_lines_are_kept(self, tmp_path: Path) -> None:
        path = tmp_path / "runs.jsonl"
        repository = DevOpsAgentRepository(path, path.with_name("rights.jsonl"))
        await repository.create(a_run(run_id="run-1"))
        first = path.read_bytes()

        await repository.create(a_run(run_id="run-2"))

        assert path.read_bytes().startswith(first)
        assert path.read_bytes().endswith(b"\n")

    async def test_text_is_stored_in_utf8(self, tmp_path: Path) -> None:
        path = tmp_path / "runs.jsonl"
        run = a_run(reads=[DevOpsAgentRead(target=ReadTarget.REPOSITORY, reference="caf\u00e9.py")])

        await DevOpsAgentRepository(path, path.with_name("rights.jsonl")).create(run)

        assert await DevOpsAgentRepository(path, path.with_name("rights.jsonl")).read(RecordId(value="run-1")) == run

    async def test_empty_lines_are_left_out_when_reading(self, tmp_path: Path) -> None:
        path = tmp_path / "runs.jsonl"
        await DevOpsAgentRepository(path, path.with_name("rights.jsonl")).create(a_run())
        path.write_text("\n\n" + path.read_text(encoding="utf-8") + "\n", encoding="utf-8")

        assert len(await DevOpsAgentRepository(path, path.with_name("rights.jsonl")).list(7)) == 1

    async def test_a_parent_that_is_a_file_makes_the_write_refused(self, tmp_path: Path) -> None:
        parent = tmp_path / "parent"
        parent.write_text("not a folder", encoding="utf-8")

        with pytest.raises(SEJsonLinesFileUnwritableError):
            await DevOpsAgentRepository(parent / "runs.jsonl", parent / "rights.jsonl").create(a_run())

    async def test_a_folder_at_the_path_makes_the_write_refused(self, tmp_path: Path) -> None:
        path = tmp_path / "runs.jsonl"
        path.mkdir()

        with pytest.raises((SEJsonLinesFileUnwritableError, SEJsonLinesFileUnreadableError)):
            await DevOpsAgentRepository(path, path.with_name("rights.jsonl")).create(a_run())

    async def test_a_folder_at_the_path_makes_the_read_refused(self, tmp_path: Path) -> None:
        path = tmp_path / "runs.jsonl"
        path.mkdir()

        with pytest.raises(SEJsonLinesFileUnreadableError):
            await DevOpsAgentRepository(path, path.with_name("rights.jsonl")).read(RecordId(value="run-1"))

    async def test_a_file_that_is_not_utf8_makes_the_read_refused(self, tmp_path: Path) -> None:
        path = tmp_path / "runs.jsonl"
        path.write_bytes(b"\xff\xfe\xfa\n")

        with pytest.raises(SEJsonLinesFileUnreadableError):
            await DevOpsAgentRepository(path, path.with_name("rights.jsonl")).read(RecordId(value="run-1"))

    async def test_a_run_holding_a_line_break_is_refused(self, tmp_path: Path) -> None:
        repository = DevOpsAgentRepository(tmp_path / "runs.jsonl", tmp_path / "rights.jsonl")

        with pytest.raises(SEJsonLinesFileUnwritableError):
            await asyncio.to_thread(repository._append, "a\nb")

    async def test_every_run_is_listed_in_stored_order(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path)
        await repository.create(a_run("run-1", request=1))
        await repository.create(a_run("run-2", request=2))

        assert [run.run_id.value for run in await repository.list(None)] == ["run-1", "run-2"]

    async def test_no_run_lists_as_empty(self, tmp_path: Path) -> None:
        assert await a_repository(tmp_path).list(None) == []

    async def test_a_run_is_stored_with_its_identifiers_as_plain_texts(self, tmp_path: Path) -> None:
        path = tmp_path / "runs.jsonl"
        await DevOpsAgentRepository(path, path.with_name("rights.jsonl")).create(a_run())

        stored = json.loads(path.read_text(encoding="utf-8").splitlines()[0])

        assert stored["run_id"] == "run-1"
        assert stored["customer_ref"] == "cust-1"

    async def test_a_line_written_before_the_typed_identifiers_is_read_back(self, tmp_path: Path) -> None:
        path = tmp_path / "runs.jsonl"
        run = a_run()
        path.write_text(run.model_dump_json() + "\n", encoding="utf-8")

        assert await DevOpsAgentRepository(path, path.with_name("rights.jsonl")).read(RecordId(value="run-1")) == run

    @pytest.mark.parametrize("operation", ["create", "read", "list"])
    async def test_the_first_record_of_each_public_method_is_an_info_start_line(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        repository = a_repository(tmp_path)

        with caplog.at_level(logging.DEBUG):
            match operation:
                case "create":
                    await repository.create(a_run())
                case "read":
                    await repository.read(RecordId(value="run-1"))
                case _:
                    await repository.list(7)

        assert caplog.records[0].levelno == logging.INFO
        assert caplog.records[0].getMessage().startswith("Start ")
