from __future__ import annotations

from typing import Dict, List

import pytest
from pydantic import JsonValue

from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.source.copy.company_source.sector import CompanySourceSectorAdapter
from common_storage_lib.tables.source.copy.company_source.company_source import CompanySourceTable
from common_storage_lib.tables.source.copy.company_source.sector import CompanySourceSectorTable
from erp_models.ids.company_id import CompanyId
from erp_models.records.copy.company.source import CompanySource


class TestCompanySourceSectorAdapter:
    """The tests of the adapter of the sectors of a company, one row per distinct sector."""

    def test_the_adapter_serves_the_company_source_sector_table(self) -> None:
        """Check that ``table`` is ``CompanySourceSectorTable``."""
        assert CompanySourceSectorAdapter(company_id=CompanyId(value="C-1")).table is CompanySourceSectorTable

    def test_the_company_is_a_required_argument(self) -> None:
        """Check that the adapter cannot be built without the company that its model lacks."""
        with pytest.raises(TypeError):
            CompanySourceSectorAdapter()  # type: ignore[call-arg]

    @pytest.mark.parametrize(
        ("document", "sectors"),
        [
            ({"sectors": ["retail", "food"]}, ["food", "retail"]),
            ({"sectors": ["retail", "retail"]}, ["retail"]),
            ({"sectors": ["retail", 3, None, ["food"]]}, ["retail"]),
            ({"sectors": "retail"}, []),
            ({"sectors": []}, []),
            ({}, []),
        ],
    )
    def test_one_row_per_distinct_text_of_the_sectors_list(
        self, document: Dict[str, JsonValue], sectors: List[str]
    ) -> None:
        """Check the rows that a document gives, and that they are the rows of the sector table only.

        Args:
            document (Dict[str, JsonValue]): The document of the company.
            sectors (List[str]): The sectors expected, sorted.
        """
        rows = CompanySourceSectorAdapter(company_id=CompanyId(value="C-1")).to_rows(CompanySource(root=document))
        assert all(isinstance(row, CompanySourceSectorTable) for row in rows)
        assert sorted((row.company_id, row.sector) for row in rows) == [("C-1", sector) for sector in sectors]

    def test_the_model_has_only_the_sectors_filled(self) -> None:
        """Check that the model built from the company row and the sector rows holds the sectors and nothing else."""
        adapter = CompanySourceSectorAdapter(company_id=CompanyId(value="C-1"))
        rows = adapter.to_rows(CompanySource(root={"country": "FR", "sectors": ["retail", "food"]}))
        model = adapter.to_model([CompanySourceTable(company_id="C-1", country="FR"), *rows])
        assert sorted(model.root["sectors"]) == ["food", "retail"]  # type: ignore[arg-type]
        assert "country" not in model.root

    def test_rows_without_the_row_of_the_company_are_refused(self) -> None:
        """Check that no model is built from no row."""
        with pytest.raises(SEAdapterRowsError):
            CompanySourceSectorAdapter(company_id=CompanyId(value="C-1")).to_model([])
