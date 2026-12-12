from __future__ import annotations

from typing import Dict, Optional

import pytest
from pydantic import JsonValue

from erp_devops.storage.copy.copy import CopyRepository
from erp_devops.storage.copy.internals.enums import CopyRecord
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.enums import CopyTool
from erp_models.records.copy.masked import MaskedCopy
from tests.storage.copy.copy.helpers import Statements, a_big_copy, a_copy

RUN = RecordId(value="run-1")


class TestCopyParts:
    """The tests of the parts of a copy that each copy tool reads."""

    def nothing(self) -> Dict[str, JsonValue]:
        """Build the fields of an empty copy part.

        Returns:
            Dict[str, JsonValue]: Empty records, logs, events and metrics.
        """
        return {"records": {}, "logs": [], "events": [], "metrics": {}}

    def only(self, **part: JsonValue) -> MaskedCopy:
        """Build the copy of the tests with every part emptied but the ones given.

        Args:
            **part (JsonValue): The parts to keep, by field name.

        Returns:
            MaskedCopy: The copy that holds only those parts.
        """
        return a_copy().model_copy(update={**self.nothing(), **part})

    @pytest.mark.parametrize(
        ("tool", "expected"),
        [
            (CopyTool.COPY_STATUS, {}),
            (CopyTool.COPY_LOGS, {"logs": a_copy().logs}),
            (CopyTool.COPY_EVENTS, {"events": a_copy().events}),
            (CopyTool.COPY_METRICS, {"metrics": a_copy().metrics}),
        ],
    )
    async def test_a_tool_reads_only_its_part(
        self, copies: CopyRepository, tool: CopyTool, expected: Dict[str, JsonValue]
    ) -> None:
        """Check that each copy tool reads its own part of the copy and leaves the other parts empty.

        Args:
            copies (CopyRepository): The repository of the copies of the test database.
            tool (CopyTool): The copy tool that reads.
            expected (Dict[str, JsonValue]): The part that the tool must give.
        """
        await copies.create(a_copy())

        assert await copies.read(record=CopyRecord.PART, run_id=RUN, tool=tool, page=None) == self.only(**expected)

    async def test_browsing_without_a_page_gives_each_record_type_with_an_empty_list(
        self, copies: CopyRepository
    ) -> None:
        """Check that browsing with no page lists each record type with no record.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
        """
        await copies.create(a_copy())

        part = await copies.read(record=CopyRecord.PART, run_id=RUN, tool=CopyTool.COPY_BROWSE, page=None)

        assert part == self.only(records={"customers": [], "users": []})

    async def test_browsing_a_page_gives_the_records_of_that_type_only(self, copies: CopyRepository) -> None:
        """Check that browsing a page gives the records of that type, and no record of the other types.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
        """
        await copies.create(a_copy())

        part = await copies.read(record=CopyRecord.PART, run_id=RUN, tool=CopyTool.COPY_BROWSE, page="customers")

        assert part == self.only(records={"customers": a_copy().records["customers"], "users": []})

    async def test_browsing_a_page_that_is_no_record_type_gives_every_type_empty(self, copies: CopyRepository) -> None:
        """Check that browsing a page that names no record type gives every type with no record.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
        """
        await copies.create(a_copy())

        part = await copies.read(record=CopyRecord.PART, run_id=RUN, tool=CopyTool.COPY_BROWSE, page="metrics")

        assert part == self.only(records={"customers": [], "users": []})

    async def test_browsing_lists_a_record_type_that_has_no_record(self, copies: CopyRepository) -> None:
        """Check that browsing lists a record type that has no record, beside one that has.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
        """
        await copies.create(a_copy().model_copy(update={"records": {"customers": [{"id": "CU-1"}], "invoices": []}}))

        part = await copies.read(record=CopyRecord.PART, run_id=RUN, tool=CopyTool.COPY_BROWSE, page=None)

        assert part is not None
        assert part.records == {"customers": [], "invoices": []}

    @pytest.mark.parametrize("tool", list(CopyTool))
    async def test_a_run_without_a_copy_has_no_part(self, copies: CopyRepository, tool: CopyTool) -> None:
        """Check that every copy tool gives ``None`` for a run that has no copy.

        Args:
            copies (CopyRepository): The repository of the copies of the test database.
            tool (CopyTool): The copy tool that reads.
        """
        assert await copies.read(record=CopyRecord.PART, run_id=RecordId(value="run-9"), tool=tool, page=None) is None

    @pytest.mark.parametrize(
        ("tool", "page"),
        [(CopyTool.COPY_STATUS, None), (CopyTool.COPY_LOGS, None), (CopyTool.COPY_BROWSE, "customers")],
    )
    async def test_a_part_takes_the_same_statements_for_10_and_for_1000_records(
        self, copies: CopyRepository, statements: Statements, tool: CopyTool, page: Optional[str]
    ) -> None:
        """Check that reading a part of a copy sends as many statements for 1000 records as for 10.

        Args:
            copies (CopyRepository): The repository of the copies of the test database.
            statements (Statements): The counter of the SQL statements that the database sends.
            tool (CopyTool): The copy tool that reads.
            page (Optional[str]): The page that is browsed, if any.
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

    async def test_the_status_part_carries_the_header_of_the_copy(self, copies: CopyRepository) -> None:
        """Check that the status part has the run, company, country, state and refresh time, and no log and no record.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
        """
        await copies.create(a_copy())

        part = await copies.read(record=CopyRecord.PART, run_id=RUN, tool=CopyTool.COPY_STATUS, page=None)

        assert part is not None
        assert (part.run_id, part.company_id, part.country, part.state, part.refreshed_at) == (
            a_copy().run_id,
            a_copy().company_id,
            a_copy().country,
            a_copy().state,
            a_copy().refreshed_at,
        )
        assert part.logs == []
        assert part.records == {}
