from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import List, Optional


class ImageFolders:
    """The image folders a change reaches: the nearest folder above each changed file with a ``Dockerfile``.

    Attributes:
        logger (Logger): Logger instance.
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the look-up.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def image_folders(self, changed: List[str], root: Path) -> List[str]:
        """Return the image folders the changed files belong to.

        Args:
            changed (List[str]): The files the ticket changed.
            root (Path): The tree the checks run in.

        Returns:
            List[str]: The nearest folder above each changed file with a ``Dockerfile``, sorted.
        """
        folders = set()
        for name in changed:
            folder = Path(name).parent
            while folder != Path("."):
                if (root / folder / "Dockerfile").is_file():
                    folders.add(str(folder))
                    break
                folder = folder.parent
        self.logger.debug("%d changed files belong to %d image folders.", len(changed), len(folders))
        return sorted(folders)
