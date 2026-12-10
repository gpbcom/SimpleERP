from __future__ import annotations

# Standard library imports
from typing import List, NamedTuple


class CatalogEntry(NamedTuple):
    """One row of a page of the data model's catalogue: an entity, or a table that no entity page describes yet.

    Attributes:
        page (str): The page that holds the row, relative to the root.
        schema (str): The schema of that page's tables.
        entity (str): The entity page, relative to the root, or an empty text.
        table (str): The table, as written, or an empty text.
        kind (str): What the rows of the table are.
        database (str): The database that holds the table, or an empty text.
        parents (List[str]): The tables it is part of, as written.
        links (List[str]): The tables it refers to, as written.
    """

    page: str
    schema: str
    entity: str
    table: str
    kind: str
    database: str
    parents: List[str]
    links: List[str]

    ####################################################################################################################
    # Publicly Exposed Methods
    ####################################################################################################################

    def qualified(self, name: str) -> str:
        """Give a table's full name.

        Args:
            name (str): The table, with or without its schema.

        Returns:
            str: The table with its schema. A name without one is in the schema of this row's table, which is the page's
                unless the row says otherwise.
        """
        home = self.table.split(".")[0] if "." in self.table and self.kind != "same" else self.schema
        return name if "." in name else f"{home}.{name}"
