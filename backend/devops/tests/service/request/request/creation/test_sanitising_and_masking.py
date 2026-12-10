from __future__ import annotations

from io import BytesIO
from typing import List

import pytest
from PIL import Image

from erp_devops.service.request.exceptions import (
    SERequestIntakeSendFailedError,
    SERequestScreenshotError,
    SERequestScreenshotUnreadableError,
)
from erp_devops.service.request.request import RequestService
from erp_devops.storage.request.request import RequestRepository
from erp_models.catalogs.request.sanitiser import SanitiserCatalog
from erp_models.ids.record_id import RecordId
from erp_models.records.request.screenshot.mask_region import MaskRegion
from tests.service.request.request.helpers import (
    BLACK,
    CATALOGS,
    COMPANY,
    ISSUES_PATH,
    PERSONAL_VALUES,
    REPORTER,
    SIGNATURE,
    TITLE_LENGTH_MAX,
    WHITE,
    a_screenshot,
    a_submission,
    json_of,
    png_bytes,
    posts_to,
)
from tests.support.logs.log_capture import LogCapture
from tests.support.stand_in.stand_in_answer import StandInAnswer
from tests.support.stand_in.stand_in_server import StandInServer


class TestSanitisingAndMasking:
    def test_the_refusal_is_a_screenshot_error(self) -> None:
        assert issubclass(SERequestScreenshotUnreadableError, SERequestScreenshotError)

    async def stored_image(self, requests: RequestRepository, submission_id: str) -> Image.Image:
        record = await requests.read(RecordId(value=submission_id))
        assert record is not None
        assert record.submission.screenshot is not None
        return Image.open(BytesIO(record.submission.screenshot.png_bytes)).convert("RGB")

    async def sent(self, server: StandInServer, field: str) -> str:
        return str(json_of(posts_to(server, ISSUES_PATH)[1])[field])

    @pytest.mark.parametrize(
        "leaked",
        [COMPANY, REPORTER, "jean.dupont@acme.fr", "+33 6 12 34 56 78", "1 234,56", "FR76", "7890 189"],
    )
    async def test_no_known_value_nor_personal_data_survives(
        self, service: RequestService, github_server: StandInServer, leaked: str
    ) -> None:
        await service.create(a_submission())

        assert leaked not in await self.sent(github_server, "title") + await self.sent(github_server, "body")

    async def test_a_known_value_is_replaced_whatever_its_case(
        self, service: RequestService, github_server: StandInServer
    ) -> None:
        await service.create(a_submission(text="acme sarl and JEAN DUPONT agree"))

        body = (await self.sent(github_server, "body")).lower()
        assert "acme sarl" not in body
        assert "jean dupont" not in body

    async def test_each_match_becomes_the_catalogue_replacement(
        self, service: RequestService, github_server: StandInServer
    ) -> None:
        catalog = SanitiserCatalog.load(CATALOGS / "sanitiser-patterns.yaml")

        await service.create(a_submission(text=f"{COMPANY} fails"))

        assert (await self.sent(github_server, "body")).startswith(f"{catalog.replacement} fails")

    async def test_a_text_without_such_data_is_unchanged(
        self, service: RequestService, github_server: StandInServer
    ) -> None:
        text = "The total is shown in the wrong colour"

        await service.create(a_submission(text=text))

        assert (await self.sent(github_server, "body")).startswith(text)

    async def test_runs_of_whitespace_are_collapsed(
        self, service: RequestService, github_server: StandInServer
    ) -> None:
        await service.create(a_submission(text="one  \n\t two"))

        assert (await self.sent(github_server, "body")).startswith("one two")

    async def test_the_title_is_the_sanitised_first_sentence(
        self, service: RequestService, github_server: StandInServer
    ) -> None:
        await service.create(a_submission(text=f"Invoices fail for {COMPANY}. Nothing else matters here."))

        title = await self.sent(github_server, "title")
        assert "Acme" not in title
        assert title.startswith("Invoices fail for")
        assert "Nothing" not in title

    @pytest.mark.parametrize("separator", ["!", "?", "\n"])
    async def test_the_title_stops_at_the_first_sentence_end(
        self, service: RequestService, github_server: StandInServer, separator: str
    ) -> None:
        await service.create(a_submission(text=f"The invoice list is empty{separator} Please look"))

        title = await self.sent(github_server, "title")
        assert title.startswith("The invoice list is empty")
        assert "Please" not in title

    async def test_the_title_is_cut_at_the_length_limit(
        self, service: RequestService, github_server: StandInServer
    ) -> None:
        await service.create(a_submission(text="word " * 100))

        assert len(await self.sent(github_server, "title")) <= TITLE_LENGTH_MAX

    async def test_no_personal_data_reaches_the_logs(self, service: RequestService) -> None:
        with LogCapture() as logs:
            await service.create(a_submission("sub-0080", screenshot=a_screenshot()))

        for value in [*PERSONAL_VALUES, "The export button does nothing"]:
            assert not logs.contains(value)

    async def test_no_personal_data_reaches_the_logs_when_sending_fails(
        self, service: RequestService, github_server: StandInServer
    ) -> None:
        github_server.answer("POST", ISSUES_PATH, StandInAnswer(status=503, body={"message": "down"}))

        with LogCapture() as logs, pytest.raises(SERequestIntakeSendFailedError):
            await service.create(a_submission("sub-0087"))

        for value in [*PERSONAL_VALUES, "The export button does nothing"]:
            assert not logs.contains(value)

    async def test_the_screenshot_is_never_sent_and_the_record_holds_the_masked_one(
        self, service: RequestService, github_server: StandInServer, requests: RequestRepository
    ) -> None:
        screenshot = a_screenshot()

        await service.create(a_submission("sub-0043", screenshot=screenshot))

        assert all(screenshot.png_base64 not in request.body for request in github_server.requests)
        image = await self.stored_image(requests, "sub-0043")
        assert image.getpixel((1, 1)) == BLACK
        assert image.getpixel((6, 6)) == WHITE

    async def test_every_pixel_of_a_region_becomes_opaque_black_and_the_others_are_unchanged(
        self, service: RequestService, requests: RequestRepository
    ) -> None:
        region = MaskRegion(x_px=2, y_px=1, width_px=3, height_px=2)

        await service.create(a_submission("sub-0081", screenshot=a_screenshot([region], png_bytes(8, 6))))

        image = await self.stored_image(requests, "sub-0081")
        for x in range(8):
            for y in range(6):
                inside = 2 <= x < 5 and 1 <= y < 3
                assert image.getpixel((x, y)) == (BLACK if inside else WHITE)

    async def test_a_region_past_the_edge_is_clipped_without_error(
        self, service: RequestService, requests: RequestRepository
    ) -> None:
        region = MaskRegion(x_px=6, y_px=4, width_px=100, height_px=100)

        await service.create(a_submission("sub-0082", screenshot=a_screenshot([region], png_bytes(8, 6))))

        image = await self.stored_image(requests, "sub-0082")
        assert image.size == (8, 6)
        assert image.getpixel((7, 5)) == BLACK
        assert image.getpixel((5, 5)) == WHITE

    async def test_a_region_wholly_outside_the_image_changes_nothing(
        self, service: RequestService, requests: RequestRepository
    ) -> None:
        region = MaskRegion(x_px=50, y_px=50, width_px=3, height_px=3)

        await service.create(a_submission("sub-0083", screenshot=a_screenshot([region], png_bytes(8, 6))))

        image = await self.stored_image(requests, "sub-0083")
        assert all(image.getpixel((x, y)) == WHITE for x in range(8) for y in range(6))

    async def test_the_regions_are_kept_with_the_screenshot(
        self, service: RequestService, requests: RequestRepository
    ) -> None:
        regions: List[MaskRegion] = [MaskRegion(x_px=0, y_px=0, width_px=1, height_px=1)]

        await service.create(a_submission("sub-0084", screenshot=a_screenshot(regions)))

        record = await requests.read(RecordId(value="sub-0084"))
        assert record is not None
        assert record.submission.screenshot is not None
        assert record.submission.screenshot.regions == regions

    async def test_the_text_chunks_of_the_input_are_gone_from_the_stored_screenshot(
        self, service: RequestService, requests: RequestRepository
    ) -> None:
        screenshot = a_screenshot([], png_bytes(text="Author\x00Jean Dupont"))
        assert b"Jean Dupont" in screenshot.png_bytes

        await service.create(a_submission("sub-0085", screenshot=screenshot))

        record = await requests.read(RecordId(value="sub-0085"))
        assert record is not None
        assert record.submission.screenshot is not None
        stored = record.submission.screenshot.png_bytes
        assert b"Jean Dupont" not in stored
        assert b"tEXt" not in stored
        assert stored.startswith(SIGNATURE)
        assert len(Image.open(BytesIO(stored)).getexif()) == 0

    async def test_bytes_with_the_signature_that_do_not_decode_are_refused_and_nothing_is_sent(
        self, service: RequestService, github_server: StandInServer, requests: RequestRepository
    ) -> None:
        screenshot = a_screenshot([], SIGNATURE + b"not a real png")

        with pytest.raises(SERequestScreenshotUnreadableError):
            await service.create(a_submission("sub-0086", screenshot=screenshot))

        assert github_server.requests == []
        assert await requests.read(RecordId(value="sub-0086")) is None
