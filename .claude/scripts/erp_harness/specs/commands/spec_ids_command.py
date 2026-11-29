from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import List, Optional

# First-party imports
from erp_harness.commands.harness_command import HarnessCommand
from erp_harness.specs.spec_id_index import SpecIdIndex


class SpecIdsCommand(HarnessCommand):
    """The command ``spec_ids.py``: print the specification page of each ID given.

    Resolve the IDs of SimpleERP's specification pages to their files, and back.

    An ID is written as the page titles write it: ``UC-F6-01``, ``S-F6-L01``, ``BR-F6-01``, ``E-F6-01``, ``FL-F6-01``
    (feature number not padded), ``REQ-T01-01``, ``S-T01-01``, ``UC-SC01-01`` (padded), ``D438``, ``D9``. Its page file
    name starts with the same parts in lower case, the feature number padded to two digits: ``uc-f06-01-<slug>.md``,
    ``req-t01-01-<slug>.md``, ``d09-<slug>.md``.

    Usage, from the repository root: ``python3 .claude/skills/ticket/scripts/spec_ids.py <ID>...`` prints the page of
    each ID, or ``unknown`` and exits 1.

    Attributes:
        root (Path): The root of the repository whose pages are read.
        logger (Logger): Logger instance.

    Notes:
        Each ID prints one line, ``<ID>: <page>`` with the page relative to the root, or ``<ID>: unknown``; the
        command exits 1 when one ID is unknown, and 0 otherwise, with no ID too.
    """

    def __init__(self, root: Optional[Path] = None, logger: Optional[Logger] = None) -> None:
        """Create the command.

        Args:
            root (Optional[Path]): The root of the repository. Defaults to the one that holds the harness.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger if logger else getLogger(__name__))
        self.root = root if root else self.REPOSITORY

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Print the page of each ID given.

        Args:
            argv (List[str]): The IDs.

        Returns:
            int: 1 when an ID is unknown, 0 otherwise.
        """
        index = SpecIdIndex(self.root)
        unknown = 0
        for spec_id in argv:
            page = index.resolve(spec_id)
            print(f"{spec_id}: {page.relative_to(self.root.resolve()).as_posix() if page else 'unknown'}")
            unknown += page is None
        self.logger.info("Resolved %d IDs, %d unknown.", len(argv), unknown)
        return 1 if unknown else 0
