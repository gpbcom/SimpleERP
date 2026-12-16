from __future__ import annotations

# Standard library imports
import re
from typing import ClassVar

# First-party imports
from erp_harness.layout.models.source_block import SourceBlock
from erp_harness.layout.paths.merges.blocks.blocks_merge import BlocksMerge


class YamlBlocksMerge(BlocksMerge):
    """The merge of two versions of a YAML file, such as the Compose file, key by key, its comments kept.

    Attributes:
        MAPPING (re.Pattern[str]): The key of a line of a mapping.

    Notes:
        - The file is never read and written again by a YAML library, which would lose its comments and its anchors.
    """

    MAPPING: ClassVar[re.Pattern[str]] = re.compile(r"""("[^"]*"|'[^']*'|[^\s:]+):(?:\s|$)""")

    ############################
    # Internal Helpers Methods #
    ############################

    def _key(self, block: SourceBlock) -> str:
        """Return the name of an entry among those of its level.

        Args:
            block (SourceBlock): The entry.

        Returns:
            str: The key of a mapping, or the whole first line of a list's item.
        """
        line = block.head.strip()
        found = None if line.startswith("- ") else self.MAPPING.match(line)
        self.logger.debug("An entry is named by its key: %s.", found is not None)
        return found[1] if found else line
