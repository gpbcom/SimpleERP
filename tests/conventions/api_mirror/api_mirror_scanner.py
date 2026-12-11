from __future__ import annotations

from pathlib import Path
from typing import ClassVar, FrozenSet, List

from tests.conventions.helpers import service_folders


class ApiMirrorScanner:
    """The rule that ``api/v1/`` mirrors ``service/`` (D586, rule 3), read from a tree.

    Every router module of ``api/v1/`` sits at the path of a module of ``service/``. The rule returns its offenders as
    texts, sorted, so that a test asserts the list is empty.

    Attributes:
        EXCEPTIONS (FrozenSet[str]): The first names below ``api/v1/`` that are not router modules.
        root (Path): The repository tree read.
    """

    EXCEPTIONS: ClassVar[FrozenSet[str]] = frozenset({"resource.py", "routers"})

    def __init__(self, root: Path) -> None:
        self.root = root

    ############################
    # Publicly Exposed Methods #
    ############################

    def unmirrored_routers(self) -> List[str]:
        """Return each router module of ``api/v1/`` that has no module at the same path of ``service/``."""
        found: List[str] = []
        for service in service_folders(self.root):
            source = service / "src"
            if not source.is_dir():
                continue
            for package in sorted(folder for folder in source.iterdir() if folder.is_dir()):
                version = package / "api" / "v1"
                if not version.is_dir():
                    continue
                for path in sorted(version.rglob("*.py")):
                    relative = path.relative_to(version)
                    if path.name == "__init__.py" or relative.parts[0] in self.EXCEPTIONS:
                        continue
                    if not (package / "service" / relative).is_file():
                        shown = path.relative_to(self.root).as_posix()
                        found.append(f"{shown}: no service/{relative.as_posix()}")
        return sorted(found)
