from __future__ import annotations

# Standard library imports
from pathlib import Path

# First-party imports
from erp_ci.spec_checks.new_statements.new_statements import NewStatements
from erp_ci.spec_checks.spec_ids.spec_ids_client import SpecIdsClient
from tests.ci.spec_checks.new_statements.helpers import make_repo

REPOSITORY = Path(__file__).resolve().parents[4]
RESOLVER = REPOSITORY / ".claude" / "skills" / "ticket" / "scripts" / "spec_ids.py"
PACKAGE = REPOSITORY / ".github" / "scripts" / "erp_ci" / "spec_checks" / "new_statements"


class TestResolverReuse:
    def test_the_ids_are_resolved_by_a_spec_ids_client_on_the_fixture_root(self, tmp_path: Path) -> None:
        root = make_repo(tmp_path)
        statements = NewStatements(root, "base", "head")
        assert isinstance(statements.spec_ids, SpecIdsClient)
        assert Path(statements.spec_ids.script).resolve() == RESOLVER.resolve()
        assert Path(statements.spec_ids.root).resolve() == root.resolve()

    def test_the_class_has_no_resolver_attribute(self, tmp_path: Path) -> None:
        assert not hasattr(NewStatements(make_repo(tmp_path), "base", "head"), "resolver")

    def test_the_package_compiles_no_id_pattern_and_loads_no_module(self) -> None:
        files = list(PACKAGE.rglob("*.py"))
        assert files
        for path in files:
            text = path.read_text(encoding="utf-8")
            for forbidden in ("UC|S|BR", "erp_harness", "importlib", "spec_from_file_location"):
                assert forbidden not in text, f"{path} contains {forbidden}"
