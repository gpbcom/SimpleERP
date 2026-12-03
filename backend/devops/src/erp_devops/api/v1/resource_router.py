from __future__ import annotations

# Standard library imports
from abc import ABC, abstractmethod

# Third-party imports
from fastapi import APIRouter


class ResourceRouter(ABC):
    """The base of the routers that are built from a class: it gives the router the application includes.

    Notes:
        - A subclass holds its services and its logger, and builds its ``APIRouter`` from its own endpoint methods.
        - The application includes ``ResourceRouter(...).router`` once, under ``/v1``.
    """

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    @abstractmethod
    def router(self) -> APIRouter:
        """The router, with its routes.

        Returns:
            APIRouter: The router the application includes.
        """
