from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class ValueKind(StrEnum):
    """The kind of one typed value row of a free-form document.

    Attributes:
        BOOLEAN: A true or false value, held in ``boolean_value``.
        DATE: A moment, held in ``date_value``.
        EMPTY_LIST: An empty list, which holds no value column.
        EMPTY_OBJECT: An empty object, which holds no value column.
        NULL: A null, which holds no value column.
        NUMBER: A number, held in ``number_value``.
        TEXT: A text, held in ``text_value``.
    """

    BOOLEAN = "boolean"
    DATE = "date"
    EMPTY_LIST = "empty-list"
    EMPTY_OBJECT = "empty-object"
    NULL = "null"
    NUMBER = "number"
    TEXT = "text"
