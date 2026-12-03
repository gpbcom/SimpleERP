from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import Dict, List, Optional, Tuple

# First-party imports
from erp_ci.api.bruno_renderer import BrunoRenderer


class BrunoCollectionFiles:
    """The generated files of one Bruno collection on disk: write them, or compare them in memory.

    Attributes:
        collection (Path): The folder of the collection, ``bruno/<name>``.
        logger (Logger): Logger instance.

    Notes:
        The hand-written tests, the environments and the ``.gitignore`` of the collection are never written,
        compared or removed: only ``bruno.json``, ``collection.bru`` and ``requests/`` are.
    """

    def __init__(self, collection: Path, logger: Optional[Logger] = None) -> None:
        """Create the files of one collection.

        Args:
            collection (Path): The folder of the collection.
            logger (Optional[Logger]): Logger instance.
        """
        self.collection = collection
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _remove_empty_folders(self) -> None:
        """Remove the empty folders left under ``requests/``, deepest first."""
        folder = self.collection / BrunoRenderer.REQUESTS
        if not folder.is_dir():
            return
        self.logger.debug("Removing the empty folders of %s.", folder.name)
        for path in sorted(folder.rglob("*"), reverse=True):
            if path.is_dir() and not any(path.iterdir()):
                path.rmdir()

    ############################
    # Publicly Exposed Methods #
    ############################

    def existing_requests(self) -> List[str]:
        """List the files under ``requests/`` of the collection, as relative paths.

        Returns:
            List[str]: The relative paths, sorted.
        """
        folder = self.collection / BrunoRenderer.REQUESTS
        if not folder.is_dir():
            self.logger.debug("The collection has no requests folder.")
            return []
        self.logger.debug("Listing the requests of %s.", self.collection.name)
        return sorted(path.relative_to(self.collection).as_posix() for path in folder.rglob("*") if path.is_file())

    def write(self, files: Dict[str, str]) -> None:
        """Write the generated files and remove the request files that are no longer generated.

        Args:
            files (Dict[str, str]): The content of each generated file, by its path relative to the collection.
        """
        for relative in self.existing_requests():
            if relative not in files:
                (self.collection / relative).unlink()
                self.logger.debug("Removed %s.", relative)
        self._remove_empty_folders()
        for relative, content in files.items():
            target = self.collection / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("w", encoding="utf-8", newline="\n") as handle:
                handle.write(content)
        self.logger.info("Wrote %d files in %s.", len(files), self.collection.name)

    def differences(self, files: Dict[str, str]) -> Tuple[List[str], List[str], List[str]]:
        """Compare the collection with the generated files in memory.

        Args:
            files (Dict[str, str]): The content of each generated file, by its path relative to the collection.

        Returns:
            Tuple[List[str], List[str], List[str]]: The missing files, the changed files and the unexpected request
            files, each a path relative to the collection.
        """
        missing: List[str] = []
        changed: List[str] = []
        for relative, content in files.items():
            target = self.collection / relative
            if not target.is_file():
                missing.append(relative)
            elif target.read_bytes() != content.encode("utf-8"):
                changed.append(relative)
        unexpected = [relative for relative in self.existing_requests() if relative not in files]
        self.logger.debug("Found %d missing, %d changed, %d unexpected.", len(missing), len(changed), len(unexpected))
        return missing, changed, unexpected
