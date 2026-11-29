from __future__ import annotations

# Standard library imports
from pathlib import Path
from typing import List

# Third-party imports
import pytest

# First-party imports
from erp_ci.spec_checks.spec_ids.spec_ids_client import SpecIdsClient
from erp_ci.spec_checks.tool_checks.tool_checks import ToolChecks
from tests.ci.spec_checks.tool_checks.helpers import RESOLVER, ROOT, SCRIPT, make_repo, run_script


class TestResolverReuse:
    def test_the_ids_are_resolved_by_the_spec_ids_client(self, tmp_path: Path) -> None:
        checks = ToolChecks(make_repo(tmp_path, {}), "base", "HEAD")
        assert isinstance(checks.spec_ids, SpecIdsClient)
        assert checks.spec_ids.script.resolve() == RESOLVER.resolve()
        assert not hasattr(checks, "resolver")

    def test_no_file_of_the_package_loads_the_harness(self) -> None:
        package = ROOT / ".github" / "scripts" / "erp_ci" / "spec_checks" / "tool_checks"
        for path in package.rglob("*.py"):
            text = path.read_text(encoding="utf-8")
            for word in ("erp_harness", "importlib", "spec_from_file_location"):
                assert word not in text, f"{path.name} names {word}"

    def test_the_script_compiles_no_id_pattern_of_its_own(self) -> None:
        assert "UC|S|BR" not in SCRIPT.read_text(encoding="utf-8")

    @pytest.mark.parametrize(
        "args",
        [[], ["--root", "x"], ["--root", "x", "--base", "base", "--head", "HEAD"], ["--unknown"]],
    )
    def test_a_usage_error_exits_with_2(self, tmp_path: Path, args: List[str]) -> None:
        result = run_script(make_repo(tmp_path, {}), args)
        assert SCRIPT.is_file()
        assert result.returncode == 2

    def test_an_unknown_ref_exits_with_2(self, tmp_path: Path) -> None:
        root = make_repo(tmp_path, {})
        out = str(tmp_path / "t.json")
        args = ["--root", str(root), "--base", "nope", "--head", "HEAD", "--out", out]
        result = run_script(root, args)
        assert SCRIPT.is_file()
        assert result.returncode == 2
