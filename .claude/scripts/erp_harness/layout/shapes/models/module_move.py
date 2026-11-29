from __future__ import annotations

# Standard library imports
from dataclasses import dataclass


@dataclass(frozen=True)
class ModuleMove:
    """One class that the shape codemod moved from a module to another.

    Attributes:
        name (str): The moved class, such as ``FeatureState``.
        old_module (str): The dotted module that defined it, relative to the ``src/`` folder.
        new_module (str): The dotted module that callers import it from now: the enums module, or the exceptions
            package that re-exports it.
    """

    name: str
    old_module: str
    new_module: str
