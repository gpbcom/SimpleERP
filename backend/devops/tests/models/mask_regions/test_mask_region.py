from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_devops.models.mask_regions.exceptions.mask_region_exceptions import (
    SEInvalidMaskRegionException,
    SEMaskRegionInvalidHeightPx,
    SEMaskRegionInvalidWidthPx,
    SEMaskRegionInvalidXPx,
    SEMaskRegionInvalidYPx,
)
from erp_devops.models.mask_regions.mask_region import MaskRegion


class TestMaskRegion:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"x_px": 0, "y_px": 10, "width_px": 100, "height_px": 1}

    def test_defaults(self) -> None:
        region = MaskRegion.model_validate(self.valid_fields())
        assert (region.x_px, region.y_px, region.width_px, region.height_px) == (0, 10, 100, 1)

    def test_full_valid_construction(self) -> None:
        region = MaskRegion(x_px=5, y_px=6, width_px=70, height_px=80)
        assert (region.x_px, region.y_px, region.width_px, region.height_px) == (5, 6, 70, 80)

    def test_the_region_is_frozen(self) -> None:
        region = MaskRegion.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            region.x_px = 3

    @pytest.mark.parametrize("field", ["x_px", "y_px", "width_px", "height_px"])
    def test_none_is_refused_because_no_field_has_a_default(self, field: str) -> None:
        fields = self.valid_fields()
        fields[field] = None
        with pytest.raises(SEInvalidMaskRegionException):
            MaskRegion.model_validate(fields)

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("x_px", -1, SEMaskRegionInvalidXPx),
            ("x_px", True, SEMaskRegionInvalidXPx),
            ("x_px", "3", SEMaskRegionInvalidXPx),
            ("x_px", 1.5, SEMaskRegionInvalidXPx),
            ("y_px", -1, SEMaskRegionInvalidYPx),
            ("y_px", False, SEMaskRegionInvalidYPx),
            ("y_px", "3", SEMaskRegionInvalidYPx),
            ("width_px", 0, SEMaskRegionInvalidWidthPx),
            ("width_px", -4, SEMaskRegionInvalidWidthPx),
            ("width_px", True, SEMaskRegionInvalidWidthPx),
            ("width_px", "3", SEMaskRegionInvalidWidthPx),
            ("height_px", 0, SEMaskRegionInvalidHeightPx),
            ("height_px", -4, SEMaskRegionInvalidHeightPx),
            ("height_px", True, SEMaskRegionInvalidHeightPx),
            ("height_px", [1], SEMaskRegionInvalidHeightPx),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            MaskRegion.model_validate(fields)

    @pytest.mark.parametrize(
        "error",
        [SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidHeightPx],
    )
    def test_each_field_exception_is_a_model_exception(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidMaskRegionException)

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["colour"] = "black"
        with pytest.raises(ValidationError):
            MaskRegion.model_validate(fields)

    def test_round_trip(self) -> None:
        region = MaskRegion.model_validate(self.valid_fields())
        assert MaskRegion.model_validate(region.model_dump(mode="json")) == region
