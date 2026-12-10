from __future__ import annotations

# Standard library imports
from typing import Dict, List, NamedTuple, Tuple


class DatabaseTable(NamedTuple):
    """One table of a page that describes a whole database, with its columns and its keys.

    Attributes:
        page (str): The page that describes it, relative to the root.
        name (str): The table, with its schema.
        rights (List[str]): What the service's database user may do.
        columns (Dict[str, str]): The type of each column.
        keys (List[Tuple[str, List[str], str]]): Each key or index: what it is, its columns and the query it serves.
    """

    page: str
    name: str
    rights: List[str]
    columns: Dict[str, str]
    keys: List[Tuple[str, List[str], str]]

    ####################################################################################################################
    # Publicly Exposed Methods
    ####################################################################################################################

    def columns_of(self, kind: str) -> List[List[str]]:
        """List the columns of each key or index of one kind.

        Args:
            kind (str): The start of what the key is, such as ``primary key``.

        Returns:
            List[List[str]]: The columns of each one, in the order of the page.
        """
        return [columns for described, columns, _ in self.keys if described.startswith(kind)]
