from __future__ import annotations

from typing import Dict

import pytest
from pydantic import JsonValue

from common_storage_lib.adapters.source.copy.company_source.value import CompanySourceValueAdapter
from common_storage_lib.tables.source.copy.company_source.company_source import CompanySourceTable
from common_storage_lib.tables.source.copy.company_source.value import CompanySourceValueTable
from erp_models.ids.company_id import CompanyId
from erp_models.records.copy.company.source import CompanySource


class TestCompanySourceValueAdapter:
    """The tests of the adapter of the document of a company, one value row per leaf."""

    def test_the_adapter_serves_the_company_source_value_table(self) -> None:
        """Check that ``table`` is ``CompanySourceValueTable``."""
        assert CompanySourceValueAdapter(company_id=CompanyId(value="C-1")).table is CompanySourceValueTable

    def test_the_company_is_a_required_argument(self) -> None:
        """Check that the adapter cannot be built without the company that its model lacks."""
        with pytest.raises(TypeError):
            CompanySourceValueAdapter()  # type: ignore[call-arg]

    def test_it_gives_the_value_rows_of_the_whole_document_and_no_other_row(self) -> None:
        """Check the company, the path and the kind of each row, the sectors included."""
        source = CompanySource(root={"country": "FR", "sectors": ["retail"], "meta": {}, "tags": [], "note": None})
        rows = CompanySourceValueAdapter(company_id=CompanyId(value="C-1")).to_rows(source)
        assert all(isinstance(row, CompanySourceValueTable) for row in rows)
        assert sorted((row.company_id, row.path, str(row.kind)) for row in rows) == [
            ("C-1", "/country", "text"),
            ("C-1", "/meta", "empty-object"),
            ("C-1", "/note", "null"),
            ("C-1", "/sectors/[0]", "text"),
            ("C-1", "/tags", "empty-list"),
        ]

    def test_an_empty_document_is_one_empty_object_row_at_the_root(self) -> None:
        """Check that ``{}`` gives one row, of kind ``empty-object``, at the path ``""``."""
        parent = CompanySourceTable(company_id="C-1")
        rows = CompanySourceValueAdapter(company_id=CompanyId(value="C-1")).to_values(parent, {})
        assert [(row.company_id, row.path, str(row.kind)) for row in rows] == [("C-1", "", "empty-object")]

    @pytest.mark.parametrize(
        "document",
        [{}, {"a": []}, {"a": {}}, {"a": None}, {"a": [[], {}, None]}, {"a": [1, {"b": "x", "c": [2.5, True]}]}],
    )
    def test_a_document_reads_back_equal_whatever_the_order_of_its_rows(self, document: Dict[str, JsonValue]) -> None:
        """Check that ``to_values`` then ``to_document`` gives the document back, for rows in the reverse order too.

        Args:
            document (Dict[str, JsonValue]): The document of a company.
        """
        adapter = CompanySourceValueAdapter(company_id=CompanyId(value="C-1"))
        rows = adapter.to_values(CompanySourceTable(company_id="C-1"), document)
        assert adapter.to_document(rows) == document
        assert adapter.to_document(list(reversed(rows))) == document
