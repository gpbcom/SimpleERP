from __future__ import annotations

import pytest

from erp_devops.api.mounted_app.mounted_app import MountedApp
from tests.api.mounted_app.mounted_app_minimal import MinimalApp


class TestMountedApp:
    def test_the_base_class_cannot_be_instantiated(self) -> None:
        with pytest.raises(TypeError):
            MountedApp()  # type: ignore[abstract]

    def test_a_subclass_with_only_asgi_app_can_be_instantiated(self) -> None:
        assert isinstance(MinimalApp(), MountedApp)

    async def test_the_default_lifespan_enters_and_leaves_without_error(self) -> None:
        entered = False
        async with MinimalApp().lifespan():
            entered = True
        assert entered
