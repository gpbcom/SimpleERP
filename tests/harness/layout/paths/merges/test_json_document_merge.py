from __future__ import annotations

# Standard library imports
import json
from pathlib import Path

# First-party imports
from erp_harness.layout.paths.mergeable_files import MergeableFiles
from erp_harness.layout.paths.merges.json_document_merge import JsonDocumentMerge
from erp_harness.models.json_types import JsonTypes

ROOT = Path(__file__).resolve().parents[5]


class TestJsonDocumentMerge:
    """Tests of the merge of the OpenAPI snapshot, key by key (TKT-16)."""

    def _written(self, *paths: str, summary: str = "") -> bytes:
        """Return a document with some paths, written as the snapshot is.

        Args:
            *paths (str): The paths of its routes.
            summary (str): The summary of each route.

        Returns:
            bytes: The document.
        """
        document: JsonTypes.Object = {"info": {"title": "x"}, "paths": {path: {"get": summary} for path in paths}}
        return json.dumps(document, indent=2, sort_keys=True).encode()

    def test_the_routes_of_both_tickets_are_kept(self) -> None:
        """Check that the routes two tickets add side by side are all kept, as the document is written."""
        merged = JsonDocumentMerge().merged(
            self._written("/a", "/d"), self._written("/a", "/b", "/d"), self._written("/a", "/c", "/d")
        )
        assert merged == self._written("/a", "/b", "/c", "/d")

    def test_a_route_one_ticket_removed_stays_removed(self) -> None:
        """Check that a route one version removed is not brought back by the other."""
        merged = JsonDocumentMerge().merged(self._written("/a", "/b"), self._written("/a"), self._written("/a", "/b"))
        assert merged == self._written("/a")

    def test_a_value_both_changed_is_left_to_a_person(self) -> None:
        """Check that a value both versions changed in different ways is not merged."""
        mine, theirs = self._written("/a", summary="mine"), self._written("/a", summary="theirs")
        assert JsonDocumentMerge().merged(self._written("/a"), mine, theirs) is None

    def test_a_route_one_removed_and_the_other_changed_is_left_to_a_person(self) -> None:
        """Check that a route one version removed and the other changed is not merged."""
        changed = self._written("/a", "/b", summary="new")
        assert JsonDocumentMerge().merged(self._written("/a", "/b"), self._written("/a"), changed) is None

    def test_a_document_written_another_way_is_left_to_a_person(self) -> None:
        """Check that a document without sorted keys, or no JSON, is not merged."""
        merge, document = JsonDocumentMerge(), self._written("/a")
        assert merge.merged(document, document, b'{"b": 1, "a": 2}') is None
        assert merge.merged(document, document, b"<<<<<<< mine") is None

    def test_the_snapshot_of_each_service_is_mergeable(self) -> None:
        """Check that the snapshots of the repository are found and read: merged with themselves, they do not change."""
        snapshots = sorted(ROOT.glob("backend/*/tests/api/openapi-before.json"))
        assert snapshots
        for path in snapshots:
            name, content = path.relative_to(ROOT).as_posix(), path.read_bytes()
            assert MergeableFiles().is_mergeable(name)
            assert MergeableFiles().merge(name, content, content, content) == content
