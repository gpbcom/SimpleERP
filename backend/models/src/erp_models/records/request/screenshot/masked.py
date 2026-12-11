from __future__ import annotations

# Standard library imports
import base64
import binascii
from typing import ClassVar, List

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.records.request.screenshot.exceptions import SEMaskedScreenshotInvalidPngBase64
from erp_models.records.request.screenshot.mask_region import MaskRegion


class MaskedScreenshot(FrozenErpModel):
    """A screenshot of the customer's screen, masked in the browser before it is sent (BR-F25-13).

    Attributes:
        PNG_BYTES_MAX (int): The largest PNG accepted, in bytes (5 MiB).
        PNG_SIGNATURE (bytes): The eight bytes every PNG starts with.
        png_base64 (str): The PNG, encoded in base64.
        regions (List[MaskRegion]): The rectangles that were painted over.

    Notes:
        - **The PNG is checked for its signature and its size only: it is never decoded as an image.**
        - The masked pixels are gone before the PNG arrives, so the service never holds the unmasked screen.
    """

    PNG_BYTES_MAX: ClassVar[int] = 5242880
    PNG_SIGNATURE: ClassVar[bytes] = b"\x89PNG\r\n\x1a\n"

    model_config = ConfigDict(extra="forbid", frozen=True)

    png_base64: str = Field(description="The masked screenshot, a PNG encoded in base64.")
    regions: List[MaskRegion] = Field(default_factory=list, description="The rectangles painted over in the browser.")

    ##############
    # Validators #
    ##############

    @field_validator("png_base64", mode="before")
    def validate_png_base64(cls, value: JsonValue) -> JsonValue:
        """Validate ``png_base64``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped base64 text.

        Raises:
            SEMaskedScreenshotInvalidPngBase64: When it is not base64 of a PNG of ``PNG_BYTES_MAX`` bytes or less.
        """
        if not isinstance(value, str) or not value.strip():
            raise SEMaskedScreenshotInvalidPngBase64(
                f"Invalid png_base64: {type(value).__name__}. "  # noqa: E501
                "Must be a non-empty base64 text."
            )
        text = value.strip()
        if len(text) > (cls.PNG_BYTES_MAX // 3 + 1) * 4:
            raise SEMaskedScreenshotInvalidPngBase64(
                "Invalid png_base64: too long. "  # noqa: E501
                f"Must decode to {cls.PNG_BYTES_MAX} bytes or fewer."
            )
        try:
            data = base64.b64decode(text, validate=True)
        except (binascii.Error, ValueError) as error:
            raise SEMaskedScreenshotInvalidPngBase64(
                "Invalid png_base64: not base64. "  # noqa: E501
                "Must be a PNG encoded in base64."
            ) from error
        if not data.startswith(cls.PNG_SIGNATURE):
            raise SEMaskedScreenshotInvalidPngBase64(
                "Invalid png_base64: not a PNG. "  # noqa: E501
                "Must start with the PNG signature."
            )
        if len(data) > cls.PNG_BYTES_MAX:
            raise SEMaskedScreenshotInvalidPngBase64(
                f"Invalid png_base64: {len(data)} bytes. "  # noqa: E501
                f"Must be {cls.PNG_BYTES_MAX} bytes or fewer."
            )
        return text

    @field_validator("regions", mode="before")
    def validate_regions(cls, value: JsonValue) -> JsonValue:
        """Validate ``regions``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The regions, or the default when ``None``.
        """
        if value is None:
            return cls.model_fields["regions"].get_default(call_default_factory=True)
        return value

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def png_bytes(self) -> bytes:
        """Return the decoded PNG.

        Returns:
            bytes: The bytes of the PNG.
        """
        return base64.b64decode(self.png_base64)
