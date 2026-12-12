from __future__ import annotations

# Standard library imports
from abc import ABC, abstractmethod
from logging import Logger, getLogger
from typing import List, Optional, Type

# First-party imports
from common_storage_lib.tables.base.table import TableBase


class TableAdapter[ModelT, RowT: TableBase](ABC):
    """The abstract adapter between one model and the rows of its table and its child tables.

    Attributes:
        logger (Logger): Logger instance.

    Notes:
        - **An adapter is the only place that knows both a table and its model** (D601).
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Initialise the adapter.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    @abstractmethod
    def table(self) -> Type[RowT]:
        """Give the table class of the model's own row.

        Returns:
            Type[RowT]: The table class.

        Raises:
            NotImplementedError: When `table` is not implemented.
        """
        raise NotImplementedError("The `table` property must be implemented in children classes")

    @abstractmethod
    def to_rows(self, model: ModelT) -> List[TableBase]:
        """Give the rows of a model: those of its table, then those of its child tables, parents first.

        Args:
            model (ModelT): The model.

        Returns:
            List[TableBase]: The rows, each an instance of its table class.

        Raises:
            NotImplementedError: When `to_rows` is not implemented.
        """
        raise NotImplementedError("The `to_rows` method must be implemented in children classes")

    @abstractmethod
    def to_model(self, rows: List[TableBase]) -> ModelT:
        """Build a model back from its rows.

        Args:
            rows (List[TableBase]): The rows of the model's table and of its child tables.

        Returns:
            ModelT: The model.

        Raises:
            NotImplementedError: When `to_model` is not implemented.
        """
        raise NotImplementedError("The `to_model` method must be implemented in children classes")
