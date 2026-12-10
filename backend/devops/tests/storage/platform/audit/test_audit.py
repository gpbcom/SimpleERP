from __future__ import annotations

import asyncio
import json
import logging
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Optional

import pytest

from erp_devops.storage.bases.exceptions.json_lines_file_errors import (
    SEJsonLinesFileUnreadableError,
    SEJsonLinesFileUnwritableError,
)
from erp_devops.storage.platform.audit import AuditRepository
from erp_devops.storage.platform.exceptions import SEAuditRecordUnreadableError, SEAuditStorageError
from erp_models.ids.record_id import RecordId
from erp_models.records.platform.audit.entry import AuditEntry
from erp_models.records.platform.audit.enums import AuditDecision, AuditKind
from erp_models.schema.requests.platform.audit.query import AuditQuery


class TestAuditRepository:
    START = datetime(2026, 1, 1, 10, 0, tzinfo=UTC)

    def an_entry(
        self,
        number: int,
        kind: AuditKind = AuditKind.READ,
        request: Optional[int] = 7,
        run_id: str = "run-1",
    ) -> AuditEntry:
        return AuditEntry(
            entry_id=RecordId(value=f"{number:032x}"),
            at=self.START + timedelta(minutes=number),
            kind=kind,
            decision=AuditDecision.ALLOWED,
            request=request,
            run_id=RecordId(value=run_id),
            subject=f"subject-{number}",
        )

    def a_repository(self, tmp_path: Path) -> AuditRepository:
        return AuditRepository(tmp_path / "audit.jsonl")

    def test_the_refusal_is_an_audit_storage_error(self) -> None:
        assert issubclass(SEAuditRecordUnreadableError, SEAuditStorageError)

    async def test_an_empty_trail_lists_nothing(self, tmp_path: Path) -> None:
        assert await self.a_repository(tmp_path).list(AuditQuery()) == []

    async def test_an_appended_entry_is_queried_back(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        entry = self.an_entry(1)

        await repository.create(entry)

        assert await repository.list(AuditQuery()) == [entry]

    async def test_every_read_appended_is_returned(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        entries = [self.an_entry(number) for number in range(1, 11)]
        for entry in entries:
            await repository.create(entry)

        found = await repository.list(AuditQuery(kind=AuditKind.READ))

        assert found == entries

    async def test_entries_are_returned_oldest_first(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        for number in (3, 1, 2):
            await repository.create(self.an_entry(number))

        entries = await repository.list(AuditQuery())

        assert [entry.at for entry in entries] == sorted(entry.at for entry in entries)

    async def test_the_trail_survives_a_new_repository_on_the_same_file(self, tmp_path: Path) -> None:
        await self.a_repository(tmp_path).create(self.an_entry(1))

        assert len(await self.a_repository(tmp_path).list(AuditQuery())) == 1

    async def test_one_line_is_stored_per_entry(self, tmp_path: Path) -> None:
        path = tmp_path / "audit.jsonl"
        repository = AuditRepository(path)

        await repository.create(self.an_entry(1))
        await repository.create(self.an_entry(2))

        assert len(path.read_text(encoding="utf-8").splitlines()) == 2

    async def test_the_kind_filter_keeps_that_kind_only(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        await repository.create(self.an_entry(1, kind=AuditKind.READ))
        await repository.create(self.an_entry(2, kind=AuditKind.WRITE))

        entries = await repository.list(AuditQuery(kind=AuditKind.WRITE))

        assert [entry.kind for entry in entries] == [AuditKind.WRITE]

    async def test_the_request_filter_keeps_that_request_only(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        await repository.create(self.an_entry(1, request=7))
        await repository.create(self.an_entry(2, request=8))
        await repository.create(self.an_entry(3, request=None))

        entries = await repository.list(AuditQuery(request=8))

        assert [entry.request for entry in entries] == [8]

    async def test_the_run_filter_keeps_that_run_only(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        await repository.create(self.an_entry(1, run_id="run-1"))
        await repository.create(self.an_entry(2, run_id="run-2"))

        entries = await repository.list(AuditQuery(run_id=RecordId(value="run-2")))

        assert [entry.run_id for entry in entries] == [RecordId(value="run-2")]

    async def test_the_since_bound_is_inclusive(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        for number in (1, 2, 3):
            await repository.create(self.an_entry(number))

        entries = await repository.list(AuditQuery(since=self.START + timedelta(minutes=2)))

        assert [entry.entry_id for entry in entries] == [RecordId(value=f"{2:032x}"), RecordId(value=f"{3:032x}")]

    async def test_the_until_bound_is_inclusive(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        for number in (1, 2, 3):
            await repository.create(self.an_entry(number))

        entries = await repository.list(AuditQuery(until=self.START + timedelta(minutes=2)))

        assert [entry.entry_id for entry in entries] == [RecordId(value=f"{1:032x}"), RecordId(value=f"{2:032x}")]

    async def test_every_filter_given_must_match(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        await repository.create(self.an_entry(1, kind=AuditKind.READ, request=7))
        await repository.create(self.an_entry(2, kind=AuditKind.WRITE, request=7))
        await repository.create(self.an_entry(3, kind=AuditKind.READ, request=8))

        entries = await repository.list(AuditQuery(kind=AuditKind.READ, request=7))

        assert [entry.entry_id for entry in entries] == [RecordId(value=f"{1:032x}")]

    async def test_the_list_ignores_the_paging_of_the_query(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        for number in range(1, 8):
            await repository.create(self.an_entry(number))

        entries = await repository.list(AuditQuery(offset=2, limit=3))

        assert [entry.entry_id for entry in entries] == [RecordId(value=f"{number:032x}") for number in range(1, 8)]

    async def test_an_entry_is_read_by_its_identifier(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        entry = self.an_entry(1)
        await repository.create(entry)

        assert await repository.read(entry.entry_id) == entry
        assert await repository.read(RecordId(value=f"{2:032x}")) is None

    @pytest.mark.parametrize("line", ["not json", "[]", '{"entry_id": "x"}', '{"content": "secret"}'])
    async def test_a_stored_line_that_does_not_validate_is_refused(self, tmp_path: Path, line: str) -> None:
        path = tmp_path / "audit.jsonl"
        path.write_text(line + "\n", encoding="utf-8")

        with pytest.raises(SEAuditRecordUnreadableError):
            await AuditRepository(path).list(AuditQuery())

    async def test_an_entry_holding_a_line_break_is_refused(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)

        with pytest.raises(SEJsonLinesFileUnwritableError):
            await asyncio.to_thread(repository._append, "a\nb")

    async def test_a_parent_that_is_a_file_makes_the_write_refused(self, tmp_path: Path) -> None:
        parent = tmp_path / "parent"
        parent.write_text("not a folder", encoding="utf-8")

        with pytest.raises(SEJsonLinesFileUnwritableError):
            await AuditRepository(parent / "audit.jsonl").create(self.an_entry(1))

    async def test_a_folder_at_the_path_makes_the_read_refused(self, tmp_path: Path) -> None:
        path = tmp_path / "audit.jsonl"
        path.mkdir()

        with pytest.raises(SEJsonLinesFileUnreadableError):
            await AuditRepository(path).list(AuditQuery())

    async def test_a_file_that_is_not_utf8_makes_the_read_refused(self, tmp_path: Path) -> None:
        path = tmp_path / "audit.jsonl"
        path.write_bytes(b"\xff\xfe\xfa\n")

        with pytest.raises(SEJsonLinesFileUnreadableError):
            await AuditRepository(path).list(AuditQuery())

    async def test_an_entry_is_written_with_its_identifiers_as_plain_texts(self, tmp_path: Path) -> None:
        await self.a_repository(tmp_path).create(self.an_entry(1))

        line = json.loads((tmp_path / "audit.jsonl").read_text(encoding="utf-8").splitlines()[0])

        assert line["entry_id"] == f"{1:032x}"
        assert line["run_id"] == "run-1"

    async def test_a_line_written_before_the_typed_identifiers_is_read_back(self, tmp_path: Path) -> None:
        entry = self.an_entry(1)
        old_line = json.dumps({**json.loads(entry.model_dump_json()), "entry_id": f"{1:032x}", "run_id": "run-1"})
        (tmp_path / "audit.jsonl").write_text(old_line + "\n", encoding="utf-8")

        assert await self.a_repository(tmp_path).list(AuditQuery()) == [entry]

    @pytest.mark.parametrize("operation", ["create", "read", "list"])
    async def test_the_first_record_of_each_public_method_is_an_info_start_line(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        repository = self.a_repository(tmp_path)

        with caplog.at_level(logging.DEBUG):
            match operation:
                case "create":
                    await repository.create(self.an_entry(1))
                case "read":
                    await repository.read(RecordId(value=f"{1:032x}"))
                case _:
                    await repository.list(AuditQuery())

        assert caplog.records[0].levelno == logging.INFO
        assert caplog.records[0].getMessage().startswith("Start ")
