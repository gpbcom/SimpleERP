from __future__ import annotations

# Third-party imports
import pytest

# First-party imports
from tests.ci.specs_feature.helpers import World, base_world


@pytest.fixture
def world() -> World:
    return base_world()
