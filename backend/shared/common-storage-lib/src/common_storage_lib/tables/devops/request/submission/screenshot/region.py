from __future__ import annotations

# Third-party imports
from sqlalchemy import CheckConstraint, ForeignKeyConstraint, Integer, PrimaryKeyConstraint, SmallInteger, Text
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.tables.base.table import TableBase


class RequestScreenshotRegionTable(TableBase):
    """One rectangle painted over in a screenshot.

    Attributes:
        __tablename__ (str): The table ``request_screenshot_region`` of the schema ``devops``.
        __table_args__ (tuple): The keys, the checks and the indexes of the table, and its schema.
        submission_id (str): The submission.
        position (int): The place of the region among the regions of the image.
        x_px (int): The left edge, in pixels.
        y_px (int): The top edge, in pixels.
        width_px (int): The width, in pixels.
        height_px (int): The height, in pixels.
    """

    __tablename__ = "request_screenshot_region"
    __table_args__ = (
        PrimaryKeyConstraint("submission_id", "position", name="request_screenshot_region_pkey"),
        ForeignKeyConstraint(
            ["submission_id"],
            ["devops.request_screenshot.submission_id"],
            name="request_screenshot_region_submission_id_fkey",
            ondelete="CASCADE",
        ),
        CheckConstraint("position >= 0", name="request_screenshot_region_position_check"),
        CheckConstraint("x_px >= 0", name="request_screenshot_region_x_px_check"),
        CheckConstraint("y_px >= 0", name="request_screenshot_region_y_px_check"),
        CheckConstraint("width_px >= 1", name="request_screenshot_region_width_px_check"),
        CheckConstraint("height_px >= 1", name="request_screenshot_region_height_px_check"),
        {"schema": "devops"},
    )

    submission_id: Mapped[str] = mapped_column(Text, primary_key=True)
    position: Mapped[int] = mapped_column(SmallInteger, primary_key=True)
    x_px: Mapped[int] = mapped_column(Integer)
    y_px: Mapped[int] = mapped_column(Integer)
    width_px: Mapped[int] = mapped_column(Integer)
    height_px: Mapped[int] = mapped_column(Integer)
