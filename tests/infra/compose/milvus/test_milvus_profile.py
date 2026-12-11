from __future__ import annotations

from typing import List, cast

from tests.infra.compose.images.helpers import COMPOSE, services


class TestMilvusProfile:
    def test_every_milvus_service_is_only_started_by_the_ai_profile(self) -> None:
        offenders: List[str] = []
        for name, service in services(COMPOSE).items():
            text = f"{name} {service.get('image', '')}".lower()
            if "milvus" in text and cast(List[str], service.get("profiles")) != ["ai"]:
                offenders.append(name)
        assert not offenders, f"Milvus must have the profile ai alone: {offenders}."
