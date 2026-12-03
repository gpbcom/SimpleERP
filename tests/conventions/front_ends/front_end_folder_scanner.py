from __future__ import annotations

from collections import defaultdict
from pathlib import Path
from typing import ClassVar, Dict, FrozenSet, List, Tuple

from tests.conventions.helpers import FRONTEND_FOLDER, SKIPPED_FOLDERS


class FrontEndFolderScanner:
    """The front-end folder rules of D580, read from every app of one repository tree.

    An app is a folder of ``frontend/`` with a ``package.json``, but for the shared packages of
    ``frontend/packages/``. Each rule returns its offenders as texts, sorted, so that a test asserts the list is
    empty.

    Attributes:
        LAYERS (Tuple[str, ...]): The layer folders of an app's ``src/``, whose files sit in an entity sub-folder.
        SHARED_PACKAGES (str): The folder of the shared packages, which are no app.
        SOURCE (str): The source folder of an app.
        MANIFEST (str): The file that makes a folder an app.
        REPEATABLE_NAMES (FrozenSet[str]): The file names that several files of one app may share.
        root (Path): The repository tree read.
    """

    LAYERS: ClassVar[Tuple[str, ...]] = ("api", "components", "composables", "stores", "views", "locales")
    SHARED_PACKAGES: ClassVar[str] = "packages"
    SOURCE: ClassVar[str] = "src"
    MANIFEST: ClassVar[str] = "package.json"
    REPEATABLE_NAMES: ClassVar[FrozenSet[str]] = frozenset({"index.ts"})

    def __init__(self, root: Path) -> None:
        self.root = root

    ############################
    # Internal Helpers Methods #
    ############################

    def _relative(self, path: Path) -> str:
        """Return a path relative to the root, in posix form."""
        return path.relative_to(self.root).as_posix()

    def _apps(self) -> List[Path]:
        """Return the folder of every app, sorted."""
        base = self.root / FRONTEND_FOLDER
        manifests = [*base.glob(f"*/{self.MANIFEST}"), *base.glob(f"*/*/{self.MANIFEST}")]
        return sorted(
            manifest.parent
            for manifest in manifests
            if manifest.parent.relative_to(base).parts[0] != self.SHARED_PACKAGES
            and not SKIPPED_FOLDERS.intersection(manifest.parent.relative_to(base).parts)
        )

    def _files(self, folder: Path) -> List[Path]:
        """Return the files under a folder, without the installed or generated ones, sorted."""
        return sorted(
            path
            for path in folder.rglob("*")
            if path.is_file() and not SKIPPED_FOLDERS.intersection(path.relative_to(folder).parts)
        )

    ############################
    # Publicly Exposed Methods #
    ############################

    def files_outside_entity_folders(self) -> List[str]:
        """Return each file that sits directly in a layer folder of an app's ``src/``, sorted."""
        found: List[str] = []
        for app in self._apps():
            for layer in self.LAYERS:
                folder = app / self.SOURCE / layer
                if folder.is_dir():
                    found.extend(self._relative(path) for path in folder.iterdir() if path.is_file())
        return sorted(found)

    def duplicate_names(self) -> List[str]:
        """Return each file name shared by several files of one app's ``src/``, as ``app: name: paths``."""
        found: List[str] = []
        for app in self._apps():
            names: Dict[str, List[str]] = defaultdict(list)
            for path in self._files(app / self.SOURCE):
                if path.name not in self.REPEATABLE_NAMES:
                    names[path.name].append(self._relative(path))
            found.extend(
                f"{self._relative(app)}: {name}: {', '.join(sorted(paths))}"
                for name, paths in names.items()
                if len(paths) > 1
            )
        return sorted(found)
