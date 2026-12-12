from __future__ import annotations

# Third-party imports
from sqlalchemy import DDL, CheckConstraint, ForeignKeyConstraint, LargeBinary, PrimaryKeyConstraint, Text
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.tables.base.table import TableBase


class RequestScreenshotTable(TableBase):
    """The masked screenshot of a submission, apart so that no list reads an image.

    Attributes:
        __tablename__ (str): The table ``request_screenshot`` of the schema ``devops``.
        __table_args__ (tuple): The keys, the checks and the indexes of the table, and its schema.
        submission_id (str): The submission.
        png (bytes): The image, 5 MiB at most, stored uncompressed.
    """

    __tablename__ = "request_screenshot"
    __table_args__ = (
        PrimaryKeyConstraint("submission_id", name="request_screenshot_pkey"),
        ForeignKeyConstraint(
            ["submission_id"],
            ["devops.request.submission_id"],
            name="request_screenshot_submission_id_fkey",
            ondelete="CASCADE",
        ),
        CheckConstraint("octet_length(png) <= 5242880", name="request_screenshot_png_check"),
        {
            "schema": "devops",
            "listeners": [
                ("after_create", DDL("ALTER TABLE devops.request_screenshot ALTER COLUMN png SET STORAGE EXTERNAL"))
            ],
        },
    )

    submission_id: Mapped[str] = mapped_column(Text, primary_key=True)
    png: Mapped[bytes] = mapped_column(LargeBinary)
