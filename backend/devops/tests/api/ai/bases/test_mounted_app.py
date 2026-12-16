from __future__ import annotations

import pytest

from erp_devops.api.ai.bases.mounted_app import MountedApp
from tests.api.ai.bases.mounted_app_minimal import MinimalApp


class TestMountedApp:
    """Tests of MountedApp."""

    def test_the_base_class_cannot_be_instantiated(self) -> None:
        """Check that the base class cannot be instantiated."""
        with pytest.raises(TypeError):
            MountedApp()  # type: ignore[abstract]

    def test_a_subclass_with_only_asgi_app_can_be_instantiated(self) -> None:
        """Check that a subclass with only asgi app can be instantiated."""
        assert isinstance(MinimalApp(), MountedApp)

    async def test_the_default_lifespan_enters_and_leaves_without_error(self) -> None:
        """Check that the default lifespan enters and leaves without error."""
        entered = False
        async with MinimalApp().lifespan():
            entered = True
        assert entered
