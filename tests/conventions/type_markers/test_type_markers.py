from __future__ import annotations

from pathlib import Path

from tests.conventions.type_markers.type_marker_scanner import TypeMarkerScanner


class TestTypeMarkers:
    """The ``py.typed`` marker rule, judged on the repository itself."""

    def test_every_package_of_the_repository_ships_its_marker(self) -> None:
        """Check that every import package of a ``src/`` folder holds a ``py.typed`` marker."""
        root = Path(__file__).resolve().parents[3]
        assert TypeMarkerScanner(root).unmarked_packages() == []
