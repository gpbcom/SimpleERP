from __future__ import annotations

import asyncio
from typing import Dict

import pytest
from pydantic import JsonValue

from erp_devops.storage.bases.database import Database
from erp_devops.storage.copy.copy import CopyRepository
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.masked import MaskedCopy
from erp_models.schema.responses.copy.enums import CopyState
from tests.storage.copy.copy.helpers import Statements, a_big_copy, a_copy


class TestMaskedCopies:
    """The tests of the masked copies that the copy repository saves and reads."""

    async def replace_then_give_up(self, database: Database, copies: CopyRepository) -> None:
        """Save a new copy of the run in a transaction, then fail before the transaction ends.

        Args:
            database (Database): The open database of the test.
            copies (CopyRepository): The repository of the copies of the test database.

        Raises:
            RuntimeError: Always, once the copy is saved.
        """
        async with database.transaction():
            await copies.create(a_copy(logs=("new one", "new two")))
            raise RuntimeError("The caller gave up.")

    async def attempt(self, copies: CopyRepository, operation: str) -> None:
        """Call an operation that the repository does not support, on the run ``run-1``.

        Args:
            copies (CopyRepository): The repository of the copies of the test database.
            operation (str): The operation, ``update``, ``delete``, or any other value for ``list``.
        """
        run = RecordId(value="run-1")
        match operation:
            case "update":
                await copies.update(run, NoPayload())
            case "delete":
                await copies.delete(run)
            case _:
                await copies.list(NoPayload())

    async def test_a_saved_copy_is_read_back_equal(self, copies: CopyRepository) -> None:
        """Check that a saved copy is read back equal.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
        """
        await copies.create(a_copy())

        assert await copies.read(RecordId(value="run-1")) == a_copy()

    async def test_creating_gives_back_the_copy_saved(self, copies: CopyRepository) -> None:
        """Check that saving a copy returns the same copy.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
        """
        assert await copies.create(a_copy()) == a_copy()

    async def test_a_run_never_saved_has_no_copy(self, copies: CopyRepository) -> None:
        """Check that reading a run that was never saved gives ``None``.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
        """
        assert await copies.read(RecordId(value="run-9")) is None

    async def test_the_copies_of_two_runs_stay_apart(self, copies: CopyRepository) -> None:
        """Check that two runs each read back their own copy.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
        """
        await copies.create(a_copy("run-1", logs=("first",)))
        await copies.create(a_copy("run-2", logs=("second",)))

        assert await copies.read(RecordId(value="run-1")) == a_copy("run-1", logs=("first",))
        assert await copies.read(RecordId(value="run-2")) == a_copy("run-2", logs=("second",))

    async def test_a_second_save_for_the_same_run_replaces_the_first_whole(self, copies: CopyRepository) -> None:
        """Check that saving a smaller copy of a run replaces the first one, with none of its old content left.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
        """
        await copies.create(a_copy(logs=("old one", "old two", "old three")))
        smaller = a_copy(logs=("new",)).model_copy(
            update={"records": {"customers": []}, "events": [], "metrics": {"error_rate": 0.5}}
        )

        await copies.create(smaller)

        assert await copies.read(RecordId(value="run-1")) == smaller

    async def test_a_record_type_without_a_record_is_kept(self, copies: CopyRepository) -> None:
        """Check that a record type that holds no record is still there when the copy is read back.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
        """
        copy = a_copy().model_copy(update={"records": {"customers": [{"id": "CU-1"}], "invoices": []}})

        await copies.create(copy)

        stored = await copies.read(RecordId(value="run-1"))
        assert stored is not None
        assert stored.records == {"customers": [{"id": "CU-1"}], "invoices": []}

    @pytest.mark.parametrize(
        "update",
        [
            {"records": {"customers": [{"id": "CU-1", "tags": [], "extra": {}, "note": None}]}},
            {"events": [{"kind": "invoice.failed", "details": {}, "causes": [], "trace": None}]},
            {"records": {"settings": [{"nested": {"list": [], "object": {}, "null": None, "flag": False}}]}},
            {"events": [{"kind": "a", "count": 0, "ratio": 0.5}, {"kind": "b", "count": 1, "ratio": 1.0}]},
        ],
        ids=["record-values", "event-values", "nested-values", "several-events"],
    )
    async def test_empty_lists_empty_objects_and_nulls_of_the_values_are_read_back(
        self, copies: CopyRepository, update: Dict[str, JsonValue]
    ) -> None:
        """Check that records and events with an empty list, an empty object or a null are read back equal.

        Args:
            copies (CopyRepository): The repository of the copies of the test database.
            update (Dict[str, JsonValue]): The records or events that replace the ones of the copy.
        """
        copy = a_copy().model_copy(update=update)

        await copies.create(copy)

        assert await copies.read(RecordId(value="run-1")) == copy

    async def test_a_held_copy_without_content_is_read_back(self, copies: CopyRepository) -> None:
        """Check that a copy held for a person, with no records, logs, events or metrics, is read back equal.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
        """
        held = MaskedCopy(
            run_id=RecordId(value="run-5"),
            company_id=a_copy().company_id,
            country="FR",
            state=CopyState.HELD_FOR_PERSON,
            refreshed_at=a_copy().refreshed_at,
        )

        await copies.create(held)

        assert await copies.read(RecordId(value="run-5")) == held

    async def test_the_ids_are_read_back_as_typed_ids(self, copies: CopyRepository) -> None:
        """Check that the run and the company of a copy come back as typed identifiers.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
        """
        await copies.create(a_copy())

        stored = await copies.read(RecordId(value="run-1"))

        assert stored is not None
        assert isinstance(stored.run_id, RecordId)
        assert stored.company_id.value == "C-laptop-seeded"

    async def test_a_copy_replaced_inside_a_transaction_that_fails_is_left_as_it_was(
        self, database: Database, copies: CopyRepository
    ) -> None:
        """Check that a copy replaced in a transaction that fails is rolled back to the copy before it.

        Args:
            database (Database): The open database of the test.
            copies (CopyRepository): The repository of the copies of the test database.
        """
        await copies.create(a_copy(logs=("old",)))

        with pytest.raises(RuntimeError):
            await self.replace_then_give_up(database, copies)

        assert await copies.read(RecordId(value="run-1")) == a_copy(logs=("old",))

    async def test_two_saves_of_one_run_at_once_leave_one_of_them_whole(self, copies: CopyRepository) -> None:
        """Check that two concurrent saves of one run leave one of the two copies, whole.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
        """
        first = a_big_copy("run-1", 30)
        second = a_big_copy("run-1", 50)

        await asyncio.gather(copies.create(first), copies.create(second), return_exceptions=True)

        assert await copies.read(RecordId(value="run-1")) in (first, second)

    @pytest.mark.parametrize("operation", ["update", "delete", "list"])
    async def test_a_refused_operation_keeps_the_copy(self, copies: CopyRepository, operation: str) -> None:
        """Check that a refused ``update``, ``delete`` or ``list`` raises the not supported error and keeps the copy.

        Args:
            copies (CopyRepository): The repository of the copies of the test database.
            operation (str): The unsupported operation that is called.
        """
        await copies.create(a_copy())

        with pytest.raises(SEOperationNotSupportedError):
            await self.attempt(copies, operation)

        assert await copies.read(RecordId(value="run-1")) == a_copy()

    async def test_saving_takes_the_same_statements_for_10_and_for_1000_records(
        self, copies: CopyRepository, statements: Statements
    ) -> None:
        """Check that saving a copy of 1000 records sends as many statements as saving one of 10.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
            statements (Statements): The counter of the SQL statements that the database sends.
        """
        statements.reset()
        await copies.create(a_big_copy("run-10", 10))
        for_ten = statements.count
        statements.reset()
        await copies.create(a_big_copy("run-1000", 1000))

        assert for_ten > 0
        assert statements.count == for_ten

    async def test_reading_takes_the_same_statements_for_10_and_for_1000_records(
        self, copies: CopyRepository, statements: Statements
    ) -> None:
        """Check that reading a copy of 1000 records sends as many statements as reading one of 10.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
            statements (Statements): The counter of the SQL statements that the database sends.
        """
        await copies.create(a_big_copy("run-10", 10))
        await copies.create(a_big_copy("run-1000", 1000))
        statements.reset()
        await copies.read(RecordId(value="run-10"))
        for_ten = statements.count
        statements.reset()
        await copies.read(RecordId(value="run-1000"))

        assert for_ten > 0
        assert statements.count == for_ten
