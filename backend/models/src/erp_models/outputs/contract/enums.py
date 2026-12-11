from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class ContractChangeKind(StrEnum):
    """The kinds of breaking change the contract check reports (REQ-T05-05).

    Attributes:
        PATH_REMOVED (str): A path of the committed document is gone.
        OPERATION_REMOVED (str): An operation of a path is gone.
        PARAMETER_REMOVED (str): A parameter of an operation is gone.
        SCHEMA_REMOVED (str): A component schema is gone.
        PROPERTY_REMOVED (str): A property of a schema is gone.
        TYPE_CHANGED (str): The type of a property or a parameter changed.
    """

    PATH_REMOVED = "path-removed"
    OPERATION_REMOVED = "operation-removed"
    PARAMETER_REMOVED = "parameter-removed"
    SCHEMA_REMOVED = "schema-removed"
    PROPERTY_REMOVED = "property-removed"
    TYPE_CHANGED = "type-changed"
