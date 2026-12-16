from __future__ import annotations

from starlette.responses import PlainTextResponse
from starlette.types import ASGIApp

from erp_devops.api.ai.bases.mounted_app import MountedApp


class MinimalApp(MountedApp):
    """Helper class MinimalApp of the AI tests."""

    def asgi_app(self) -> ASGIApp:
        """Return a plain text application.

        Returns:
            The result.
        """
        return PlainTextResponse("ok")
