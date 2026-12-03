from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import PurePosixPath
from typing import ClassVar, Optional


class PlanFileGlobs:
    """The reading of a task's ``files`` entry, a path, a folder or a glob, shared by every check of a plan's paths.

    Attributes:
        GLOB_MARK (str): The character that makes a part of a ``files`` entry a glob.
        logger (Logger): Logger instance.

    Notes:
        - **A glob of ``files`` owns what it matches** (``records/**``, ``backend/shared/*/src/**``,
          ``tests/test_*.py``): ``**`` matches any number of folders, ``*`` any part of one name.
        - **Both readers of the ``files`` share it** (TKT-3, TKT-19): the gate's stale-path check
          (``StalePlanPaths``) and the integrate step's scope (``TaskScope``). Each read ``dir/**`` as the literal
          path ``dir/**`` once: the gate refused T1.46's K16 and K19 (L-59), then integrate refused all 152 paths
          K10 moved under its own ``backend/models/src/erp_models/**``.
    """

    GLOB_MARK: ClassVar[str] = "*"

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the reading.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def is_glob(self, entry: str) -> bool:
        """Tell whether a ``files`` entry is a glob.

        Args:
            entry (str): The entry.

        Returns:
            bool: ``True`` when one of its parts holds a ``*``.
        """
        return self.GLOB_MARK in entry

    def owned_folder(self, entry: str) -> str:
        """Return the path a ``files`` entry owns, its trailing glob parts removed (``dir/**`` owns ``dir``).

        Args:
            entry (str): The entry, a path or a glob.

        Returns:
            str: The path, without its trailing slash and the trailing parts that hold a ``*``.
        """
        parts = [part for part in entry.strip().split("/") if part]
        while parts and self.GLOB_MARK in parts[-1]:
            parts.pop()
        owned = "/".join(parts)
        if owned != entry.strip().rstrip("/"):
            self.logger.debug("%s owns the folder %s.", entry, owned)
        return owned

    def covers(self, entry: str, name: str) -> bool:
        """Tell whether a ``files`` entry is the path ``name``, a folder that holds it, or a glob that matches it.

        Args:
            entry (str): A file, a folder or a glob of a task.
            name (str): A path of the repository.

        Returns:
            bool: ``True`` when ``entry`` covers ``name``.
        """
        folder = entry.strip().rstrip("/")
        if not folder or not name:
            self.logger.debug("An empty entry or path covers nothing.")
            return False
        if self.is_glob(folder):
            matched = PurePosixPath(name).full_match(folder)
            self.logger.debug("The glob %s matches %s: %s.", folder, name, matched)
            return matched
        return name == folder or name.startswith(folder + "/")
