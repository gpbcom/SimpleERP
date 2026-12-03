from __future__ import annotations

import base64
import struct
import zlib
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_devops.models.mask_regions.mask_region import MaskRegion
from erp_devops.models.masked_screenshots.exceptions.masked_screenshot_exceptions import (
    SEInvalidMaskedScreenshotException,
    SEMaskedScreenshotInvalidPngBase64,
)
from erp_devops.models.masked_screenshots.masked_screenshot import MaskedScreenshot


class TestMaskedScreenshot:
    def chunk(self, kind: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

    def png_bytes(self) -> bytes:
        header = struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0)
        pixels = zlib.compress(b"\x00\x00\x00\x00")
        return (
            b"\x89PNG\r\n\x1a\n" + self.chunk(b"IHDR", header) + self.chunk(b"IDAT", pixels) + self.chunk(b"IEND", b"")
        )

    def png_base64(self) -> str:
        return base64.b64encode(self.png_bytes()).decode("ascii")

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"png_base64": self.png_base64()}

    def test_defaults(self) -> None:
        screenshot = MaskedScreenshot.model_validate(self.valid_fields())
        assert screenshot.png_base64 == self.png_base64()
        assert screenshot.regions == []

    def test_the_png_size_limit_is_five_mebibytes(self) -> None:
        assert MaskedScreenshot.PNG_BYTES_MAX == 5242880

    def test_full_valid_construction(self) -> None:
        region = MaskRegion(x_px=1, y_px=2, width_px=3, height_px=4)
        screenshot = MaskedScreenshot(png_base64=self.png_base64(), regions=[region])
        assert screenshot.regions == [region]
        assert screenshot.png_bytes == self.png_bytes()

    def test_a_png_of_exactly_the_limit_is_accepted(self) -> None:
        signature = b"\x89PNG\r\n\x1a\n"
        data = signature + b"\x00" * (MaskedScreenshot.PNG_BYTES_MAX - len(signature))
        screenshot = MaskedScreenshot(png_base64=base64.b64encode(data).decode("ascii"))
        assert len(screenshot.png_bytes) == MaskedScreenshot.PNG_BYTES_MAX

    def test_the_screenshot_is_frozen(self) -> None:
        screenshot = MaskedScreenshot.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            screenshot.regions = []

    def test_none_regions_become_the_default(self) -> None:
        fields = self.valid_fields()
        fields["regions"] = None
        assert MaskedScreenshot.model_validate(fields).regions == []

    def test_none_png_is_refused(self) -> None:
        with pytest.raises(SEInvalidMaskedScreenshotException):
            MaskedScreenshot.model_validate({"png_base64": None})

    def test_a_missing_png_is_refused(self) -> None:
        with pytest.raises(ValidationError):
            MaskedScreenshot.model_validate({})

    @pytest.mark.parametrize(
        "value",
        [
            "",
            "   ",
            "not base64 at all!",
            12,
            True,
            ["abc"],
            base64.b64encode(b"GIF89a-not-a-png").decode("ascii"),
            base64.b64encode(b"").decode("ascii"),
            base64.b64encode(b"\x89PNG\r\n\x1a").decode("ascii"),
        ],
    )
    def test_rejects_bad_values(self, value: JsonValue) -> None:
        with pytest.raises(SEMaskedScreenshotInvalidPngBase64):
            MaskedScreenshot.model_validate({"png_base64": value})

    def test_a_png_over_the_limit_is_refused(self) -> None:
        signature = b"\x89PNG\r\n\x1a\n"
        data = signature + b"\x00" * (MaskedScreenshot.PNG_BYTES_MAX - len(signature) + 1)
        with pytest.raises(SEMaskedScreenshotInvalidPngBase64):
            MaskedScreenshot(png_base64=base64.b64encode(data).decode("ascii"))

    def test_the_field_exception_is_a_model_exception(self) -> None:
        error: Type[Exception] = SEMaskedScreenshotInvalidPngBase64
        assert issubclass(error, SEInvalidMaskedScreenshotException)

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["caption"] = "oops"
        with pytest.raises(ValidationError):
            MaskedScreenshot.model_validate(fields)

    def test_round_trip(self) -> None:
        fields = self.valid_fields()
        fields["regions"] = [{"x_px": 0, "y_px": 0, "width_px": 5, "height_px": 5}]
        screenshot = MaskedScreenshot.model_validate(fields)
        assert MaskedScreenshot.model_validate(screenshot.model_dump(mode="json")) == screenshot
