from __future__ import annotations

# Standard library imports
import re
from pathlib import Path

# Third-party imports
import pytest

# First-party imports
from erp_ci.spec_checks.report.report import SpecCheckReport
from erp_ci.spec_checks.spec_ids.spec_ids_client import SpecIdsClient
from tests.ci.spec_checks.report.helpers import ROOT, SPEC_IDS, write_specs

REPORT_PACKAGE = ROOT / ".github" / "scripts" / "erp_ci" / "spec_checks" / "report"


class TestResolverReuse:
    def test_the_ids_are_resolved_by_a_client_of_the_ticket_skill_script(self, tmp_path: Path) -> None:
        write_specs(tmp_path)
        report = SpecCheckReport(tmp_path)
        assert isinstance(report.spec_ids, SpecIdsClient)
        assert report.spec_ids.script.resolve() == SPEC_IDS.resolve()
        assert report.spec_ids.root == tmp_path.resolve()

    def test_the_report_has_no_resolver_attribute(self, tmp_path: Path) -> None:
        write_specs(tmp_path)
        assert not hasattr(SpecCheckReport(tmp_path), "resolver")

    @pytest.mark.parametrize(
        "pattern",
        [
            r"re\.compile\(",
            r"^import re$",
            r"^from re import",
            r"erp_harness",
            r"importlib",
            r"spec_from_file_location",
        ],
    )
    def test_the_package_compiles_no_id_pattern_and_loads_no_harness_module(self, pattern: str) -> None:
        sources = sorted(REPORT_PACKAGE.rglob("*.py"))
        assert sources
        for source in sources:
            assert re.search(pattern, source.read_text(encoding="utf-8"), re.MULTILINE) is None, source
