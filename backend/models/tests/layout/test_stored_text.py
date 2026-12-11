from __future__ import annotations

import importlib
import inspect
import pkgutil
from types import ModuleType
from typing import List, Type

import pytest
from pydantic import BaseModel, RootModel

from erp_models import records
from erp_models.base.erp_model import ErpModel
from erp_models.schema import requests


class TestStoredText:
    """The tests that every record and request model guards the text it stores."""

    def models_of(self, package: ModuleType) -> List[Type[BaseModel]]:
        """Find the models defined in the modules of a package.

        Args:
            package (ModuleType): The package to walk.

        Returns:
            The Pydantic models defined in the package, each in its own module.
        """
        found: List[Type[BaseModel]] = []
        for info in pkgutil.walk_packages(package.__path__, package.__name__ + "."):
            module = importlib.import_module(info.name)
            for _, member in inspect.getmembers(module, inspect.isclass):
                if issubclass(member, BaseModel) and member.__module__ == module.__name__:
                    found.append(member)
        return found

    def test_the_walk_finds_models(self) -> None:
        """Check that the walk of the records package and of the requests package finds models."""
        assert self.models_of(records)
        assert self.models_of(requests)

    @pytest.mark.parametrize("package", [records, requests], ids=["records", "requests"])
    def test_every_model_is_an_erp_model_or_a_root_model_that_calls_the_guard(self, package: ModuleType) -> None:
        """Check that each model of the package is an ``ErpModel`` or a root model whose source calls ``TextGuard``.

        Args:
            package (ModuleType): The package to check.
        """
        offenders: List[str] = []
        for model in self.models_of(package):
            if issubclass(model, ErpModel):
                continue
            if issubclass(model, RootModel) and "TextGuard" in inspect.getsource(model):
                continue
            offenders.append(f"{model.__module__}.{model.__name__}")

        assert offenders == []
