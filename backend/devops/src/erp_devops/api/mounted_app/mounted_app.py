from __future__ import annotations

# Standard library imports
from abc import ABC, abstractmethod
from contextlib import AbstractAsyncContextManager, nullcontext

# Third-party imports
from starlette.types import ASGIApp


class MountedApp(ABC):
    """An ASGI application mounted on the FastAPI application.

    Notes:
        - A subclass returns its application from ``asgi_app``.
        - A subclass that needs a running context while it serves overrides ``lifespan``.
    """

    ############################
    # Publicly Exposed Methods #
    ############################

    @abstractmethod
    def asgi_app(self) -> ASGIApp:
        """Return the ASGI application to mount.

        Returns:
            ASGIApp: The application, served at its root.
        """

    def lifespan(self) -> AbstractAsyncContextManager[None]:
        """Return the context manager to enter while the application serves.

        Returns:
            AbstractAsyncContextManager[None]: By default a context that does nothing.
        """
        return nullcontext()
