from __future__ import annotations

# Standard library imports
from typing import FrozenSet, NamedTuple


class WorkspacePackage(NamedTuple):
    """One Python package of the uv workspace, read from its ``pyproject.toml``.

    Attributes:
        folder (str): The folder of the package, relative to the root of the repository.
        name (str): Its distribution name, lower case, with ``-`` for ``_``.
        dependencies (FrozenSet[str]): The distribution names it depends on, normalised the same way.
    """

    folder: str
    name: str
    dependencies: FrozenSet[str]
