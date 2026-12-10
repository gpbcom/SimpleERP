from __future__ import annotations

import json
from pathlib import Path

from erp_devops.storage.request.request import RequestRepository
from erp_models.ids.record_id import RecordId
from tests.storage.request.request.helpers import a_record


class TestPlainTextIds:
    async def test_a_record_file_holds_its_ids_as_plain_texts(self, tmp_path: Path) -> None:
        await RequestRepository(tmp_path).create(a_record("sub-1"))

        stored = json.loads((tmp_path / "sub-1.json").read_text(encoding="utf-8"))

        assert stored["submission"]["submission_id"] == "sub-1"
        assert stored["submission"]["request"]["company"] == "Acme"

    async def test_a_file_written_before_the_typed_ids_is_read_back(self, tmp_path: Path) -> None:
        older = json.loads(a_record("sub-1").model_dump_json())
        older["submission"]["submission_id"] = "sub-1"
        older["submission"]["request"]["company"] = "Acme"
        (tmp_path / "sub-1.json").write_text(json.dumps(older), encoding="utf-8")

        loaded = await RequestRepository(tmp_path).read(RecordId(value="sub-1"))

        assert loaded is not None
        assert loaded.submission.submission_id == RecordId(value="sub-1")
        assert str(loaded.submission.request.company) == "Acme"

    async def test_a_reference_that_cannot_name_a_file_is_none(self, tmp_path: Path) -> None:
        repository = RequestRepository(tmp_path)

        for reference in ("../secrets", "a/b", "x" * 65, "with space"):
            assert await repository.read(RecordId(value=reference)) is None
