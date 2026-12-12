from __future__ import annotations

from typing import Dict, List, Optional

import pytest
from pydantic import JsonValue

from erp_devops.storage.copy.copy import CopyRepository
from erp_devops.storage.copy.internals.enums import CopyRecord
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.enums import CopyTool
from erp_models.records.copy.masked import MaskedCopy
from tests.storage.copy.copy.helpers import Statements, a_big_copy, a_copy


class TestStatementCounts:
    """The tests that reading a masked copy takes as many statements for 1,000 records as for 10 (D601)."""

    def spread_copy(self, run_id: str, records: int) -> MaskedCopy:
        """Build a copy whose records are in as many record types as asked, one record each, with empty values.

        Args:
            run_id (str): The identifier of the run.
            records (int): The number of record types, and of events and logs.

        Returns:
            MaskedCopy: The copy.
        """
        types: Dict[str, List[Dict[str, JsonValue]]] = {
            f"type-{number}": [{"id": f"R-{number}", "tags": [], "extra": {}, "note": None}]
            for number in range(records)
        }
        return a_big_copy(run_id, records).model_copy(update={"records": types})

    @pytest.mark.parametrize("shape", ["one-type", "many-types"])
    async def test_reading_a_whole_copy_takes_the_same_statements_for_10_and_for_1000_records(
        self, copies: CopyRepository, statements: Statements, shape: str
    ) -> None:
        """Check that ``read`` sends as many statements for 1,000 records as for 10, whatever their spread.

        Args:
            copies (CopyRepository): The repository of the copies of the test database.
            statements (Statements): The counter of the SQL statements that the database sends.
            shape (str): Whether the records are of one record type or of as many types as records.
        """
        build = a_big_copy if shape == "one-type" else self.spread_copy
        await copies.create(build("run-10", 10))
        await copies.create(build("run-1000", 1000))
        statements.reset()
        await copies.read(RecordId(value="run-10"))
        for_ten = statements.count
        statements.reset()
        read = await copies.read(RecordId(value="run-1000"))

        assert read is not None
        assert len(read.events) == 1000
        assert for_ten > 0
        assert statements.count == for_ten

    @pytest.mark.parametrize(
        ("tool", "page"),
        [
            (CopyTool.COPY_STATUS, None),
            (CopyTool.COPY_LOGS, None),
            (CopyTool.COPY_EVENTS, None),
            (CopyTool.COPY_METRICS, None),
            (CopyTool.COPY_BROWSE, "customers"),
            (CopyTool.COPY_BROWSE, None),
        ],
    )
    async def test_reading_a_part_takes_the_same_statements_for_10_and_for_1000_records(
        self, copies: CopyRepository, statements: Statements, tool: CopyTool, page: Optional[str]
    ) -> None:
        """Check that ``read`` of a part sends as many statements for 1,000 records as for 10, for every tool.

        Args:
            copies (CopyRepository): The repository of the copies of the test database.
            statements (Statements): The counter of the SQL statements that the database sends.
            tool (CopyTool): The copy tool that reads.
            page (Optional[str]): The record type that ``COPY_BROWSE`` reads, if any.
        """
        await copies.create(a_big_copy("run-10", 10))
        await copies.create(a_big_copy("run-1000", 1000))
        statements.reset()
        await copies.read(record=CopyRecord.PART, run_id=RecordId(value="run-10"), tool=tool, page=page)
        for_ten = statements.count
        statements.reset()
        await copies.read(record=CopyRecord.PART, run_id=RecordId(value="run-1000"), tool=tool, page=page)

        assert for_ten > 0
        assert statements.count == for_ten

    async def test_the_statements_of_a_whole_read_do_not_depend_on_the_copy_it_reads(
        self, copies: CopyRepository, statements: Statements
    ) -> None:
        """Check that a small standard copy and a copy of 1,000 records take the same statements to read.

        Args:
            copies (CopyRepository): The repository of the copies of the test database.
            statements (Statements): The counter of the SQL statements that the database sends.
        """
        await copies.create(a_copy("run-small"))
        await copies.create(a_big_copy("run-big", 1000))
        statements.reset()
        await copies.read(RecordId(value="run-small"))
        small = statements.count
        statements.reset()
        await copies.read(RecordId(value="run-big"))

        assert statements.count == small
