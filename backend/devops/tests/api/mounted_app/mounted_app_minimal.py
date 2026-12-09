from __future__ import annotations

from starlette.responses import PlainTextResponse
from starlette.types import ASGIApp

from erp_devops.api.mounted_app.mounted_app import MountedApp


class MinimalApp(MountedApp):
    def asgi_app(self) -> ASGIApp:
        return PlainTextResponse("ok")
