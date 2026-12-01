from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import List, Optional

# Third-party imports
import yaml

# First-party imports
from erp_harness.layout.models.exceptions import SEModuleMovePlanUnreadableError
from erp_harness.layout.models.module_move import ModuleMove


class ModuleMovePlanReader:
    """Read a move plan: a YAML file ``{"moves": [{"from": <path>, "to": <path>}, ...]}``.

    Attributes:
        logger (Logger): Logger instance.
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the reader.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _refuse(self, path: Path, reason: str) -> SEModuleMovePlanUnreadableError:
        """Log a refusal and build its exception.

        Args:
            path (Path): The plan file.
            reason (str): What is wrong with it.

        Returns:
            SEModuleMovePlanUnreadableError: The exception to raise.
        """
        self.logger.error("Cannot read the move plan %s: %s", path, reason)
        return SEModuleMovePlanUnreadableError(f"Cannot read the move plan {path}: {reason}")

    def _move(self, path: Path, entry: object) -> ModuleMove:
        """Turn one entry of the plan into a move.

        Args:
            path (Path): The plan file.
            entry (object): The entry as YAML loaded it.

        Returns:
            ModuleMove: The move.

        Raises:
            SEModuleMovePlanUnreadableError: When the entry is not ``{"from": str, "to": str}``.
        """
        if not isinstance(entry, dict) or set(entry) != {"from", "to"}:
            raise self._refuse(path, "an entry must hold exactly the keys from and to.")
        source, target = entry["from"], entry["to"]
        if not (isinstance(source, str) and isinstance(target, str) and source.strip() and target.strip()):
            raise self._refuse(path, "from and to must be non-empty strings.")
        return ModuleMove(source=source.strip(), target=target.strip())

    ############################
    # Publicly Exposed Methods #
    ############################

    def read(self, path: Path) -> List[ModuleMove]:
        """Read the moves of a plan, in file order.

        Args:
            path (Path): The plan file.

        Returns:
            List[ModuleMove]: The moves.

        Raises:
            SEModuleMovePlanUnreadableError: When the file is missing, is not YAML, or is not a plan.
        """
        try:
            loaded = yaml.safe_load(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError) as error:
            raise self._refuse(path, "the file cannot be read.") from error
        except yaml.YAMLError as error:
            raise self._refuse(path, "the file is not YAML.") from error
        if not isinstance(loaded, dict) or set(loaded) != {"moves"} or not isinstance(loaded["moves"], list):
            raise self._refuse(path, "the file must be a mapping with a moves list.")
        moves = [self._move(path, entry) for entry in loaded["moves"]]
        self.logger.debug("Read %d moves from %s.", len(moves), path)
        return moves
