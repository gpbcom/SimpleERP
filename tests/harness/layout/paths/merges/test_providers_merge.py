from __future__ import annotations

# Standard library imports
import ast
from pathlib import Path
from typing import List

# First-party imports
from erp_harness.layout.paths.mergeable_files import MergeableFiles
from erp_harness.layout.paths.merges.providers_merge import ProvidersMerge

ROOT = Path(__file__).resolve().parents[5]


class TestProvidersMerge:
    """Tests of the merge of a service's ``api/dependencies.py``, provider by provider (TKT-16)."""

    def _provider(self, name: str, level: str = "debug") -> str:
        """Return a provider, as ``api/dependencies.py`` holds them.

        Args:
            name (str): The entity it provides.
            level (str): The level it logs at.

        Returns:
            str: Its text.
        """
        return (
            f'def get_{name}(request: Request) -> {name.title()}Service:\n    """Return the service.\n\n'
            "    Args:\n        request (Request): The request.\n\n"
            f'    Returns:\n        {name.title()}Service: The service.\n    """\n'
            f'    request.app.state.logger.{level}("Resolved the service.")\n    return request.app.state.{name}'
        )

    def _module(self, *names: str, fastapi: str = "Request", level: str = "debug") -> bytes:
        """Return a module with some providers and their imports.

        Args:
            *names (str): The entities it provides, in order.
            fastapi (str): What it imports from FastAPI.
            level (str): The level its providers log at.

        Returns:
            bytes: The module.
        """
        imports = [f"from erp_x.service.{name} import {name.title()}Service" for name in sorted(names)]
        head = [
            "from __future__ import annotations",
            f"# Third-party imports\nfrom fastapi import {fastapi}",
            "\n".join(["# First-party imports", *imports]),
        ]
        blocks: List[str] = ["\n\n".join(head), *(self._provider(name, level) for name in names)]
        return ("\n\n\n".join(blocks) + "\n").encode()

    def test_the_providers_of_both_tickets_are_kept_whole(self) -> None:
        """Check that two providers added at one place are kept whole, develop's first, their imports sorted."""
        merged = ProvidersMerge().merged(
            self._module("audit"),
            self._module("audit", "credit", fastapi="Path, Request"),
            self._module("audit", "roadmap", fastapi="Query, Request"),
        )
        expected = self._module("audit", "roadmap", "credit", fastapi="Path, Query, Request")
        assert merged == expected
        assert merged is not None
        ast.parse(merged)

    def test_a_provider_added_between_two_others_stays_there(self) -> None:
        """Check that a provider keeps its place after the one it follows."""
        merged = ProvidersMerge().merged(
            self._module("audit", "vote"),
            self._module("audit", "credit", "vote"),
            self._module("audit", "vote", "zone"),
        )
        assert merged == self._module("audit", "credit", "vote", "zone")

    def test_a_provider_one_ticket_removed_stays_removed(self) -> None:
        """Check that a provider one version removed is not brought back, nor its import."""
        merged = ProvidersMerge().merged(
            self._module("audit", "vote"), self._module("audit"), self._module("audit", "vote", "zone")
        )
        assert merged == self._module("audit", "zone")

    def test_a_provider_both_changed_is_left_to_a_person(self) -> None:
        """Check that a provider both versions changed in different ways is not merged."""
        base, mine = self._module("audit"), self._module("audit", level="info")
        assert ProvidersMerge().merged(base, mine, self._module("audit", level="warning")) is None

    def test_a_long_import_is_written_as_ruff_writes_it(self) -> None:
        """Check that an import over the line length is written one name per line."""
        names = [f"AVeryLongNameNumber{letter}" for letter in "ABCDEF"]
        lines = ProvidersMerge()._import_lines({("erp_x.service", name) for name in names})
        assert lines == ["\n".join(["from erp_x.service import (", *(f"    {name}," for name in names), ")"])]

    def test_a_module_holding_anything_else_is_left_to_a_person(self) -> None:
        """Check that a module with more than imports and providers, or a conflict marker, is not merged."""
        merge, module = ProvidersMerge(), self._module("audit")
        assert merge.merged(module, module, module + b"\n\nVALUE = 1\n") is None
        assert merge.merged(module, module, module + b"<<<<<<< mine\n") is None

    def test_the_providers_of_each_service_are_mergeable(self) -> None:
        """Check that the modules of the repository are found and read: merged with themselves, they do not change."""
        modules = sorted(ROOT.glob("backend/*/src/*/api/dependencies.py"))
        assert modules
        for path in modules:
            name, content = path.relative_to(ROOT).as_posix(), path.read_bytes()
            assert MergeableFiles().is_mergeable(name)
            assert MergeableFiles().merge(name, content, content, content) == content, name
