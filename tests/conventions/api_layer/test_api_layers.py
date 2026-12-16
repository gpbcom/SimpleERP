from __future__ import annotations

from pathlib import Path
from typing import ClassVar, List

import pytest

from tests.conventions.api_layer.api_layer_scanner import ApiLayerScanner


class TestApiLayers:
    """Check the rule 1 of D600 on the repository.

    Attributes:
        ROOT (ClassVar[Path]): The repository root.
    """

    ROOT: ClassVar[Path] = Path(__file__).resolve().parents[3]

    def test_no_api_layer_holds_a_stray_entry(self) -> None:
        """Check that every ``api/`` layer and ``ai/`` folder of the repository keeps D600."""
        assert ApiLayerScanner(self.ROOT).stray_entries() == []

    @pytest.mark.parametrize(
        "layer",
        [
            "backend/devops/src/erp_devops/api",
            "backend/platform/src/erp_platform/api",
            "backend/shared/context/src/erp_context/api",
        ],
    )
    def test_the_known_layers_are_listed(self, layer: str) -> None:
        """Check that the ``api/`` folders of the known packages are found.

        Args:
            layer (str): The layer, relative to the root.
        """
        layers: List[Path] = ApiLayerScanner(self.ROOT).api_layers()
        assert self.ROOT / layer in layers
