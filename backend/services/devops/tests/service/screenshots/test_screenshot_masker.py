from __future__ import annotations

import base64
import io
import struct
import zlib
from typing import List, Tuple

import pytest
from PIL import Image

from erp_devops.models.intake.screenshots.mask_region import MaskRegion
from erp_devops.models.intake.screenshots.masked_screenshot import MaskedScreenshot
from erp_devops.service.screenshots.exceptions import SEScreenshotError, SEScreenshotUnreadableError
from erp_devops.service.screenshots.screenshot_masker import ScreenshotMasker


class TestScreenshotMasker:
    WIDTH: int = 8
    HEIGHT: int = 6
    SIGNATURE: bytes = b"\x89PNG\r\n\x1a\n"
    WHITE: Tuple[int, int, int] = (255, 255, 255)
    BLACK: Tuple[int, int, int] = (0, 0, 0)

    def chunk(self, kind: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

    def png(self, text: str = "") -> bytes:
        header = struct.pack(">IIBBBBB", self.WIDTH, self.HEIGHT, 8, 2, 0, 0, 0)
        rows = b"".join(b"\x00" + bytes(self.WHITE) * self.WIDTH for _ in range(self.HEIGHT))
        text_chunk = self.chunk(b"tEXt", text.encode("latin-1")) if text else b""
        return (
            self.SIGNATURE
            + self.chunk(b"IHDR", header)
            + text_chunk
            + self.chunk(b"IDAT", zlib.compress(rows))
            + self.chunk(b"IEND", b"")
        )

    def screenshot(self, regions: List[MaskRegion], data: bytes = b"") -> MaskedScreenshot:
        return MaskedScreenshot(png_base64=base64.b64encode(data or self.png()).decode("ascii"), regions=regions)

    def image(self, screenshot: MaskedScreenshot) -> Image.Image:
        return Image.open(io.BytesIO(screenshot.png_bytes)).convert("RGB")

    def test_every_pixel_of_a_region_becomes_opaque_black(self) -> None:
        region = MaskRegion(x_px=2, y_px=1, width_px=3, height_px=2)
        image = self.image(ScreenshotMasker().mask(self.screenshot([region])))

        for x in range(2, 5):
            for y in range(1, 3):
                assert image.getpixel((x, y)) == self.BLACK

    def test_a_pixel_outside_every_region_is_unchanged(self) -> None:
        region = MaskRegion(x_px=2, y_px=1, width_px=3, height_px=2)
        image = self.image(ScreenshotMasker().mask(self.screenshot([region])))

        assert image.getpixel((0, 0)) == self.WHITE
        assert image.getpixel((5, 1)) == self.WHITE
        assert image.getpixel((2, 3)) == self.WHITE
        assert image.getpixel((7, 5)) == self.WHITE

    def test_a_region_past_the_edge_is_clipped_without_error(self) -> None:
        region = MaskRegion(x_px=6, y_px=4, width_px=100, height_px=100)
        image = self.image(ScreenshotMasker().mask(self.screenshot([region])))

        assert image.size == (self.WIDTH, self.HEIGHT)
        assert image.getpixel((7, 5)) == self.BLACK
        assert image.getpixel((5, 5)) == self.WHITE

    def test_a_region_wholly_outside_the_image_changes_nothing(self) -> None:
        region = MaskRegion(x_px=50, y_px=50, width_px=3, height_px=3)
        image = self.image(ScreenshotMasker().mask(self.screenshot([region])))

        assert all(image.getpixel((x, y)) == self.WHITE for x in range(self.WIDTH) for y in range(self.HEIGHT))

    def test_the_regions_are_returned_with_the_screenshot(self) -> None:
        regions = [MaskRegion(x_px=0, y_px=0, width_px=1, height_px=1)]

        assert ScreenshotMasker().mask(self.screenshot(regions)).regions == regions

    def test_the_text_chunks_of_the_input_are_gone_from_the_output(self) -> None:
        screenshot = self.screenshot([], self.png("Author\x00Jean Dupont"))
        assert b"Jean Dupont" in screenshot.png_bytes

        masked = ScreenshotMasker().mask(screenshot)

        assert b"Jean Dupont" not in masked.png_bytes
        assert b"tEXt" not in masked.png_bytes
        assert not Image.open(io.BytesIO(masked.png_bytes)).info.get("Author")

    def test_the_output_is_a_png_with_no_exif(self) -> None:
        masked = ScreenshotMasker().mask(self.screenshot([]))

        assert masked.png_bytes.startswith(self.SIGNATURE)
        assert len(Image.open(io.BytesIO(masked.png_bytes)).getexif()) == 0

    def test_bytes_with_the_signature_that_do_not_decode_are_refused(self) -> None:
        broken = self.SIGNATURE + b"not a real png"

        with pytest.raises(SEScreenshotUnreadableError):
            ScreenshotMasker().mask(self.screenshot([], broken))

    def test_the_refusal_is_a_screenshot_error(self) -> None:
        assert issubclass(SEScreenshotUnreadableError, SEScreenshotError)
