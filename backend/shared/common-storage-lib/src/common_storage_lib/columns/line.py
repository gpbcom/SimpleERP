from __future__ import annotations

# Standard library imports
from typing import ClassVar, Tuple
from uuid import UUID

# Third-party imports
from sqlalchemy import CheckConstraint, Integer, Text, Uuid, text
from sqlalchemy.orm import Mapped, declared_attr, mapped_column


class LineColumns:
    """The columns of a line: its key, its company and its position in its parent.

    Attributes:
        id (UUID): The key, a version 7 UUID given by the database.
        company_id (str): The company, as ``CompanyId`` writes it.
        position (int): The position in the parent, 0 or more.

    Notes:
        - The mixin adds the ``<table>_position_check`` constraint through ``__table_args__``: a table with its own
          ``__table_args__`` adds a constraint of the same name to it.
    """

    __tablename__: ClassVar[str]

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, server_default=text("uuidv7()"))
    company_id: Mapped[str] = mapped_column(Text, nullable=False)
    position: Mapped[int] = mapped_column(Integer, nullable=False)

    ############################
    # Publicly Exposed Methods #
    ############################

    @declared_attr.directive
    def __table_args__(cls) -> Tuple[CheckConstraint, ...]:  # noqa: N805
        """Give the table arguments of a table with these columns.

        Returns:
            Tuple[CheckConstraint, ...]: The ``<table>_position_check`` constraint.
        """
        return (CheckConstraint("position >= 0", name=f"{cls.__tablename__}_position_check"),)
