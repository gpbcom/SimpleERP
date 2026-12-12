from __future__ import annotations

from typing import Dict, Optional

import pytest
from pydantic import JsonValue

from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.source.copy.company_source.company_source import CompanySourceAdapter
from common_storage_lib.tables.source.copy.company_source.company_source import CompanySourceTable
from common_storage_lib.tables.source.copy.company_source.sector import CompanySourceSectorTable
from common_storage_lib.tables.source.copy.company_source.value import CompanySourceValueTable
from erp_models.ids.company_id import CompanyId
from erp_models.records.copy.company.source import CompanySource


class TestCompanySourceAdapter:
    """The tests of the aggregate adapter of the data of a hosted company, whose model holds no company id."""

    def test_the_adapter_serves_the_company_source_table(self) -> None:
        """Check that ``table`` is ``CompanySourceTable``."""
        assert CompanySourceAdapter(company_id=CompanyId(value="C-1")).table is CompanySourceTable

    def test_the_company_is_a_required_argument(self) -> None:
        """Check that the adapter cannot be built without the company that its model lacks."""
        with pytest.raises(TypeError):
            CompanySourceAdapter()  # type: ignore[call-arg]

    @pytest.mark.parametrize(
        ("document", "country"),
        [
            ({"country": "FR"}, "FR"),
            ({"country": 33}, None),
            ({"country": None}, None),
            ({"name": "Acme"}, None),
        ],
    )
    def test_the_country_is_the_text_of_the_document_or_nothing(
        self, document: Dict[str, JsonValue], country: Optional[str]
    ) -> None:
        """Check that the row's ``country`` is the document's ``country`` when that is text, else ``None``.

        Args:
            document (Dict[str, JsonValue]): The document of the company.
            country (Optional[str]): The country that the row must hold.
        """
        rows = CompanySourceAdapter(company_id=CompanyId(value="C-1")).to_rows(CompanySource(root=document))
        assert isinstance(rows[0], CompanySourceTable)
        assert (rows[0].company_id, rows[0].country) == ("C-1", country)

    def test_the_rows_are_the_company_then_its_values_then_its_sectors(self) -> None:
        """Check the order of the rows, parents first, and the sector rows, one per distinct text of the list."""
        document: Dict[str, JsonValue] = {"country": "FR", "sectors": ["retail", "food", "retail", 3, None]}
        rows = CompanySourceAdapter(company_id=CompanyId(value="C-1")).to_rows(CompanySource(root=document))
        kinds = [type(row) for row in rows]
        assert kinds[0] is CompanySourceTable
        assert kinds.index(CompanySourceValueTable) < kinds.index(CompanySourceSectorTable)
        assert kinds == sorted(kinds, key=[CompanySourceTable, CompanySourceValueTable, CompanySourceSectorTable].index)
        assert sorted(row.sector for row in rows if isinstance(row, CompanySourceSectorTable)) == ["food", "retail"]
        assert {row.company_id for row in rows} == {"C-1"}

    @pytest.mark.parametrize("sectors", ["retail", None, 3, {"retail": True}, []])
    def test_sectors_that_are_not_a_list_of_texts_give_no_sector_row(self, sectors: JsonValue) -> None:
        """Check that a ``sectors`` entry that is not a list with a text gives no sector row.

        Args:
            sectors (JsonValue): The ``sectors`` entry of the document.
        """
        rows = CompanySourceAdapter(company_id=CompanyId(value="C-1")).to_rows(CompanySource(root={"sectors": sectors}))
        assert [row for row in rows if isinstance(row, CompanySourceSectorTable)] == []

    @pytest.mark.parametrize(
        "document",
        [
            {},
            {"country": "FR", "sectors": ["retail", "food"], "name": "Acme"},
            {"sectors": [], "meta": {}, "note": None},
            {"lines": [{"sku": "A", "quantity": 2}, {}, []], "paid": True, "ratio": 2.5},
        ],
    )
    def test_a_document_reads_back_equal_from_all_its_rows_or_from_its_values_alone(
        self, document: Dict[str, JsonValue]
    ) -> None:
        """Check that ``to_rows`` then ``to_model`` gives an equal model, with ``[]``, ``{}`` and null in it.

        Args:
            document (Dict[str, JsonValue]): The document of the company.
        """
        adapter = CompanySourceAdapter(company_id=CompanyId(value="C-1"))
        source = CompanySource(root=document)
        rows = adapter.to_rows(source)
        assert adapter.to_model(rows) == source
        assert adapter.to_model([row for row in rows if isinstance(row, CompanySourceValueTable)]) == source

    def test_no_rows_are_refused(self) -> None:
        """Check that no document is built from no row."""
        with pytest.raises(SEAdapterRowsError):
            CompanySourceAdapter(company_id=CompanyId(value="C-1")).to_model([])
