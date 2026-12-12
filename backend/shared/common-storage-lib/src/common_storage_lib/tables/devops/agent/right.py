from __future__ import annotations

# Standard library imports
from datetime import datetime

# Third-party imports
from sqlalchemy import Boolean, CheckConstraint, DateTime, Text
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.tables.base.table import TableBase


class AgentRightTable(TableBase):
    """Whether the agents hold a permission on a repository.

    Attributes:
        repository (str): The repository, as owner/name.
        permission (str): The permission.
        granted (bool): Whether the permission is granted.
        changed_by (str): Who changed it.
        changed_at (datetime): When it changed.
        __tablename__ (str): The name of the table, without its schema.
        __table_args__ (tuple): The constraints, the indexes and the schema of the table.
    """

    __tablename__ = "agent_right"
    __table_args__ = (
        CheckConstraint(
            "char_length(repository) BETWEEN 1 AND 256 AND repository ~ '^[^/[:space:]]+/[^/[:space:]]+$'",
            name="agent_right_repository_check",
        ),
        CheckConstraint(
            "permission IN ('contents', 'deploy', 'issues', 'masked-copy-read', 'merge', 'pull_requests', "
            "'remove-approval-label', 'set-ready')",
            name="agent_right_permission_check",
        ),
        CheckConstraint("changed_by IN ('maintainer', 'hosting-engineer')", name="agent_right_changed_by_check"),
        {"schema": "devops"},
    )

    repository: Mapped[str] = mapped_column(Text, primary_key=True, nullable=False)
    permission: Mapped[str] = mapped_column(Text, primary_key=True, nullable=False)
    granted: Mapped[bool] = mapped_column(Boolean, nullable=False)
    changed_by: Mapped[str] = mapped_column(Text, nullable=False)
    changed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
