from __future__ import annotations

from erp_devops.models.intake.exceptions.mask_region.se_invalid_mask_region_exception import (
    SEInvalidMaskRegionException,
)


class SEMaskRegionInvalidYPx(SEInvalidMaskRegionException):
    """Exception raised when an invalid ``y_px`` is provided."""
