from __future__ import annotations

import pytest

from tests.boundary.agpl_boundary_scanner import AgplBoundaryScanner
from tests.boundary.helpers import SERVICE_ROOT, agpl_root


class TestAgplBoundary:
    def test_the_closed_service_copies_and_links_no_agpl_source(self) -> None:
        root = agpl_root()
        if root is None:
            pytest.fail(
                "The AGPL sources are not found. Set ERP_AGPL_SOURCES to the SimpleERP checkout, or run from inside it."
            )
        assert AgplBoundaryScanner(SERVICE_ROOT, root).offenders() == []
