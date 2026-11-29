from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from operator import attrgetter
from pathlib import Path
from typing import List, Optional

# First-party imports
from erp_harness.layout.shapes.enum_grouper import EnumGrouper
from erp_harness.layout.shapes.exception_grouper import ExceptionGrouper
from erp_harness.layout.shapes.import_rewriter import ImportRewriter
from erp_harness.layout.shapes.models.exceptions import SEShapeCodemodError
from erp_harness.layout.shapes.models.module_move import ModuleMove


class ShapeCodemod:
    """Convert one package to the grouped shape of D576: grouped enums and exceptions, every import rewritten.

    Attributes:
        root (Path): The root of the repository.
        package (str): The package folder relative to the root, which holds ``src/`` and ``tests/``.
        logger (Logger): Logger instance.

    Notes:
        - **Both groupings are planned before the first write**, so that a refusal leaves the tree unchanged.
        - A second call plans nothing, so it writes nothing and returns no move.
    """

    def __init__(self, root: Path, package: str, logger: Optional[Logger] = None) -> None:
        """Create the codemod of one package.

        Args:
            root (Path): The root of the repository.
            package (str): The package folder relative to the root.
            logger (Optional[Logger]): Logger instance.
        """
        self.root = root
        self.package = package
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _source(self) -> Path:
        """Find the ``src/`` folder of the package.

        Returns:
            Path: The folder.

        Raises:
            SEShapeCodemodError: When the package has no ``src/`` folder.
        """
        source = self.root / self.package / "src"
        if not source.is_dir():
            message = f"Cannot convert {self.package}: {source} is not a folder."
            self.logger.error("%s", message)
            raise SEShapeCodemodError(message)
        return source

    ############################
    # Publicly Exposed Methods #
    ############################

    def plan(self) -> List[ModuleMove]:
        """List the moves of the package, writing nothing.

        Returns:
            List[ModuleMove]: The moves of the enums and the exceptions, sorted.

        Raises:
            SEShapeCodemodError: When the package cannot be converted.
        """
        source = self._source()
        moves = EnumGrouper(source).plan() + ExceptionGrouper(source).plan()
        self.logger.debug("Planned %d moves for %s.", len(moves), self.package)
        return sorted(moves, key=attrgetter("old_module", "name"))

    def apply(self) -> List[ModuleMove]:
        """Group the enums and the exceptions, then rewrite the imports of ``src/`` and ``tests/``.

        Returns:
            List[ModuleMove]: The moves planned before the write, ``[]`` when there is nothing left to do.

        Raises:
            SEShapeCodemodError: When the package cannot be converted, before any write.
        """
        moves = self.plan()
        if not moves:
            return []
        source = self._source()
        EnumGrouper(source).apply()
        ExceptionGrouper(source).apply()
        files: List[Path] = []
        for folder in (source, self.root / self.package / "tests"):
            files.extend(folder.rglob("*.py"))
        changed = ImportRewriter(moves).rewrite(files)
        self.logger.info("Converted %s: %d moves, %d files rewritten.", self.package, len(moves), len(changed))
        return moves
