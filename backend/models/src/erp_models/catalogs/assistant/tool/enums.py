from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class ToolEffect(StrEnum):
    """What a call of an assistant tool does (BR-F3-34).

    Attributes:
        IRREVERSIBLE (str): The tool writes and the write cannot be undone.
        READ (str): The tool only reads.
        WRITE (str): The tool writes, and the write can be undone.
    """

    IRREVERSIBLE = "irreversible"
    READ = "read"
    WRITE = "write"
