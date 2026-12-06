from __future__ import annotations

import json
from pathlib import Path
from typing import ClassVar

from erp_devops.api.app import AppFactory
from erp_models.configuration.platform.devops_config.devops_config import DevOpsConfig


class TestOpenapi:
    SNAPSHOT: ClassVar[Path] = Path(__file__).resolve().parent / "openapi-before.json"

    def test_the_openapi_document_is_the_one_before_the_change(self) -> None:
        application = AppFactory(DevOpsConfig()).build()
        snapshot = json.loads(self.SNAPSHOT.read_text(encoding="utf-8"))
        assert json.loads(json.dumps(application.openapi(), sort_keys=True)) == snapshot

    def test_the_snapshot_is_written_with_sorted_keys_and_a_two_space_indent(self) -> None:
        text = self.SNAPSHOT.read_text(encoding="utf-8")
        assert text.strip() == json.dumps(json.loads(text), indent=2, sort_keys=True)
