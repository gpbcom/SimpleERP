from __future__ import annotations

from pathlib import Path
from typing import ClassVar, FrozenSet, List, Tuple


class ApiLayerScanner:
    """The rule 1 of D600, read from a tree: what an ``api/`` layer and its ``ai/`` folder may hold.

    Attributes:
        API_FILES (FrozenSet[str]): The files allowed directly in an ``api/`` layer.
        API_FOLDERS (FrozenSet[str]): The folders allowed directly in an ``api/`` layer.
        AI_FOLDER (str): The name of the folder of the AI protocols.
        AI_FILES (FrozenSet[str]): The files allowed directly in ``ai/``.
        AI_FOLDERS (FrozenSet[str]): The folders allowed directly in ``ai/``.
        LAYER_GLOBS (Tuple[str, ...]): The patterns of the ``api/`` layers, relative to the root.
        IGNORED (FrozenSet[str]): The entry names left out, besides those starting with a dot.
        root (Path): The repository tree read.

    Notes:
        - An ``api/`` layer holds only its application files and its folders, and ``ai/`` only its protocol folders.
        - The rule returns its offenders as texts, sorted, so that a test asserts the list is empty.
    """

    API_FILES: ClassVar[FrozenSet[str]] = frozenset({"__init__.py", "app.py", "dependencies.py", "lifespan.py"})
    API_FOLDERS: ClassVar[FrozenSet[str]] = frozenset(
        {"v1", "exception_handlers", "error_handlers", "middlewares", "ai"}
    )
    AI_FOLDER: ClassVar[str] = "ai"
    AI_FILES: ClassVar[FrozenSet[str]] = frozenset({"__init__.py"})
    AI_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({"a2a", "mcp", "tool", "bases"})
    LAYER_GLOBS: ClassVar[Tuple[str, ...]] = ("backend/*/src/*/api", "backend/shared/*/src/*/api")
    IGNORED: ClassVar[FrozenSet[str]] = frozenset({"__pycache__"})

    def __init__(self, root: Path) -> None:
        """Create the scanner.

        Args:
            root (Path): The repository tree to read.
        """
        self.root = root

    ############################
    # Internal Helpers Methods #
    ############################

    def _entries(self, folder: Path) -> List[Path]:
        """Return the entries directly in a folder, without the ignored ones.

        Args:
            folder (Path): The folder read.

        Returns:
            List[Path]: The entries, sorted.
        """
        return sorted(
            entry for entry in folder.iterdir() if entry.name not in self.IGNORED and not entry.name.startswith(".")
        )

    def _stray(self, folder: Path, files: FrozenSet[str], folders: FrozenSet[str], where: str) -> List[str]:
        """Return the entries of a folder that are neither an allowed file nor an allowed folder.

        Args:
            folder (Path): The folder read.
            files (FrozenSet[str]): The file names allowed.
            folders (FrozenSet[str]): The folder names allowed.
            where (str): The name of the folder, for the text.

        Returns:
            List[str]: One text per stray entry.
        """
        found: List[str] = []
        for entry in self._entries(folder):
            allowed = folders if entry.is_dir() else files
            if entry.name not in allowed:
                found.append(f"{entry.relative_to(self.root).as_posix()}: not allowed in {where}/")
        return found

    ############################
    # Publicly Exposed Methods #
    ############################

    def api_layers(self) -> List[Path]:
        """Return every ``api/`` layer of the tree.

        Returns:
            List[Path]: The directories matching ``LAYER_GLOBS``, sorted.
        """
        layers = {path for pattern in self.LAYER_GLOBS for path in self.root.glob(pattern) if path.is_dir()}
        return sorted(layers)

    def stray_entries(self) -> List[str]:
        """Return each entry that D600 does not allow in an ``api/`` layer or its ``ai/`` folder.

        Returns:
            List[str]: The texts, sorted.
        """
        found: List[str] = []
        for layer in self.api_layers():
            found.extend(self._stray(layer, self.API_FILES, self.API_FOLDERS, "api"))
            ai = layer / self.AI_FOLDER
            if ai.is_dir():
                found.extend(self._stray(ai, self.AI_FILES, self.AI_FOLDERS, "ai"))
        return sorted(found)
