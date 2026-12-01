from __future__ import annotations

# Standard library imports
from dataclasses import dataclass


@dataclass(frozen=True)
class ModuleMove:
    """One Python module or package that the module-move codemod relocates.

    Attributes:
        source (str): The repository-relative POSIX path of a ``.py`` file or a package folder under a package's
            ``src/<pkg>/`` or ``tests/`` folder.
        target (str): The repository-relative POSIX path it moves to: a file moves to a file, a folder to a folder.
    """

    source: str
    target: str
