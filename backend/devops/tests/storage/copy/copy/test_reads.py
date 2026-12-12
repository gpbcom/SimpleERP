from __future__ import annotations

from datetime import UTC, datetime
from typing import List

import pytest

from erp_devops.storage.copy.copy import CopyRepository
from erp_devops.storage.copy.internals.enums import CopyRecord
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.enums import ReadOutcome
from erp_models.records.copy.read import CopyRead
from tests.storage.copy.copy.helpers import Statements, a_copy


class TestCopyReads:
    """The tests of the trail of the reads of the copies."""

    def a_read(
        self, run_id: str = "run-1", minute: int = 0, tool: str = "copy_logs", refused: bool = False
    ) -> CopyRead:
        """Build a read of a copy of the company ``C-laptop-seeded``, served or refused.

        Args:
            run_id (str): The identifier of the run that is read.
            minute (int): The minute of 10:00 at which the copy is read.
            tool (str): The name of the tool that reads.
            refused (bool): Whether the read is refused, with a reason, instead of served.

        Returns:
            CopyRead: The read.
        """
        return CopyRead(
            run_id=RecordId(value=run_id),
            company_id=CompanyId(value="C-laptop-seeded"),
            tool=tool,
            outcome=ReadOutcome.REFUSED if refused else ReadOutcome.SERVED,
            read_at=datetime(2027, 3, 1, 10, minute, tzinfo=UTC),
            reason="Another company." if refused else None,
        )

    async def test_creating_a_read_gives_back_the_read_saved(self, copies: CopyRepository) -> None:
        """Check that saving a read returns the same read.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
        """
        read = self.a_read()

        assert await copies.create(read) == read

    async def test_a_run_never_read_has_no_reads(self, copies: CopyRepository) -> None:
        """Check that a run that was never read has an empty list of reads.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
        """
        assert await copies.list(record=CopyRecord.READ, run_id=RecordId(value="run-1")) == []

    async def test_the_reads_of_a_run_come_back_oldest_first(self, copies: CopyRepository) -> None:
        """Check that the reads of a run come back oldest first, whatever the order they were saved in.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
        """
        reads = [self.a_read(minute=0), self.a_read(minute=1, tool="drop_table", refused=True), self.a_read(minute=2)]
        for read in reversed(reads):
            await copies.create(read)

        assert await copies.list(record=CopyRecord.READ, run_id=RecordId(value="run-1")) == reads

    @pytest.mark.parametrize(("run", "expected"), [("run-1", [0, 2]), ("run-2", [1]), ("run-3", [])])
    async def test_the_reads_are_those_of_the_run_asked(
        self, copies: CopyRepository, run: str, expected: List[int]
    ) -> None:
        """Check that the reads listed for a run are its own, by minute.

        Args:
            copies (CopyRepository): The repository of the copies of the test database.
            run (str): The identifier of the run that is listed.
            expected (List[int]): The minutes of the reads that must be listed.
        """
        await copies.create(self.a_read("run-1", minute=0))
        await copies.create(self.a_read("run-2", minute=1))
        await copies.create(self.a_read("run-1", minute=2))

        reads = await copies.list(record=CopyRecord.READ, run_id=RecordId(value=run))

        assert [read.read_at.minute for read in reads] == expected

    async def test_a_run_never_read_is_not_found(self, copies: CopyRepository) -> None:
        """Check that the last read of a run that was never read is ``None``.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
        """
        await copies.create(self.a_read("run-1"))

        assert await copies.read(record=CopyRecord.READ, run_id=RecordId(value="run-9")) is None

    async def test_the_last_read_of_a_run_is_found(self, copies: CopyRepository) -> None:
        """Check that the last read of a run is the latest one of that run and not that of another run.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
        """
        await copies.create(self.a_read("run-1", minute=0))
        last = self.a_read("run-1", minute=5, refused=True)
        await copies.create(last)
        await copies.create(self.a_read("run-2", minute=9))

        assert await copies.read(record=CopyRecord.READ, run_id=RecordId(value="run-1")) == last

    async def test_a_read_of_a_run_without_a_copy_is_kept(self, copies: CopyRepository) -> None:
        """Check that a refused read of a run that has no copy is saved and listed.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
        """
        read = self.a_read("run-never-saved", refused=True)

        await copies.create(read)

        assert await copies.read(RecordId(value="run-never-saved")) is None
        assert await copies.list(record=CopyRecord.READ, run_id=RecordId(value="run-never-saved")) == [read]

    async def test_the_reads_of_a_run_outlive_its_copy(self, copies: CopyRepository) -> None:
        """Check that saving the copy of a run again leaves its reads as they were.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
        """
        await copies.create(a_copy())
        read = self.a_read("run-1")
        await copies.create(read)

        await copies.create(a_copy(logs=("again",)))

        assert await copies.list(record=CopyRecord.READ, run_id=RecordId(value="run-1")) == [read]

    async def test_a_run_id_of_600_characters_is_cut_to_512_in_the_trail(self, copies: CopyRepository) -> None:
        """Check that a run identifier of 600 characters is cut to 512 in the saved read and listed under that one.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
        """
        saved = await copies.create(self.a_read("r" * 600, refused=True))

        assert saved.run_id == RecordId(value="r" * 512)
        assert [
            read.run_id for read in await copies.list(record=CopyRecord.READ, run_id=RecordId(value="r" * 512))
        ] == [saved.run_id]

    async def test_a_run_id_of_512_characters_is_kept_whole(self, copies: CopyRepository) -> None:
        """Check that a run identifier of 512 characters is saved with no change.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
        """
        saved = await copies.create(self.a_read("r" * 512))

        assert saved.run_id == RecordId(value="r" * 512)

    async def test_reading_with_no_key_gives_none_and_runs_no_statement(
        self, copies: CopyRepository, statements: Statements
    ) -> None:
        """Check that ``read`` with no key and no record gives ``None`` and sends no statement.

        Args:
            copies (CopyRepository): The repository of the copies of the test database.
            statements (Statements): The counter of the SQL statements that the database sends.
        """
        statements.reset()

        assert await copies.read() is None
        assert statements.count == 0
