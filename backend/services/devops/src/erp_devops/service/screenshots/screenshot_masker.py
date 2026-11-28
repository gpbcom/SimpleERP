from __future__ import annotations

# Standard library imports
import base64
import io
from logging import Logger, getLogger
from typing import ClassVar, Optional, Tuple

# Third-party imports
from PIL import Image, ImageDraw, UnidentifiedImageError

# First-party imports
from erp_devops.models.intake.screenshots.masked_screenshot import MaskedScreenshot
from erp_devops.service.screenshots.exceptions import SEScreenshotUnreadableError


class ScreenshotMasker:
    """Paint the regions of a screenshot opaque black and strip its metadata (BR-F25-13).

    Attributes:
        FILL (Tuple[int, int, int]): The opaque colour a region is filled with.
        logger (Logger): Logger instance.

    Notes:
        - The client finds the regions (T1.09) and paints them in the browser. The service applies them again, so
          that an unmasked image is never kept.
        - **The PNG is re-encoded from the pixels only: no text chunk, EXIF block or ICC profile survives.**
        - A region partly or wholly outside the image is clipped, never an error.
    """

    FILL: ClassVar[Tuple[int, int, int]] = (0, 0, 0)

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Initialise the masker.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def mask(self, screenshot: MaskedScreenshot) -> MaskedScreenshot:
        """Mask one screenshot.

        Args:
            screenshot (MaskedScreenshot): The screenshot received, with the regions to paint over.

        Returns:
            MaskedScreenshot: A new screenshot with the masked, metadata-free PNG and the same regions.

        Raises:
            SEScreenshotUnreadableError: When the bytes do not decode as an image.
        """
        try:
            with Image.open(io.BytesIO(screenshot.png_bytes)) as opened:
                opened.load()
                source = opened.convert("RGB")
        except (UnidentifiedImageError, OSError, SyntaxError, ValueError, Image.DecompressionBombError) as error:
            self.logger.error("Cannot decode a screenshot: %s.", type(error).__name__)
            raise SEScreenshotUnreadableError(
                "Unreadable screenshot. "  # noqa: E501
                "Must decode as a PNG image."
            ) from error
        width, height = source.size
        draw = ImageDraw.Draw(source)
        for region in screenshot.regions:
            left = max(region.x_px, 0)
            top = max(region.y_px, 0)
            right = min(region.x_px + region.width_px, width) - 1
            bottom = min(region.y_px + region.height_px, height) - 1
            if left > right or top > bottom:
                self.logger.debug("Skipping a region outside the %d x %d px image.", width, height)
                continue
            draw.rectangle((left, top, right, bottom), fill=self.FILL)
        output = io.BytesIO()
        source.save(output, format="PNG")
        self.logger.info("Masked %d regions on a %d x %d px image.", len(screenshot.regions), width, height)
        return MaskedScreenshot(
            png_base64=base64.b64encode(output.getvalue()).decode("ascii"),
            regions=screenshot.regions,
        )
