from __future__ import annotations

from typing import ClassVar, Dict, List, cast

import pytest
from pydantic import JsonValue

from tests.infra.compose.images.helpers import COMPOSE, E2E, ROOT, services


class TestEveryImageRunsInCompose:
    DOCKERFILES: ClassVar[List[str]] = sorted(
        str(path.relative_to(ROOT))
        for pattern in ("backend/**/Dockerfile", "frontend/**/Dockerfile")
        for path in ROOT.glob(pattern)
        if "node_modules" not in path.parts
    )

    def built(self) -> Dict[str, List[Dict[str, JsonValue]]]:
        found: Dict[str, List[Dict[str, JsonValue]]] = {}
        for path in (E2E, COMPOSE):
            for service in services(path).values():
                if "build" in service:
                    build = cast(Dict[str, str], service["build"])
                    found.setdefault(build["dockerfile"], []).append(service)
        return found

    def test_the_repository_has_images(self) -> None:
        assert self.DOCKERFILES

    @pytest.mark.parametrize("dockerfile", DOCKERFILES)
    def test_an_image_is_built_and_checked_by_a_compose_file(self, dockerfile: str) -> None:
        built = self.built()
        assert dockerfile in built, f"No Compose file builds {dockerfile}, so it cannot run locally."
        assert all(service.get("healthcheck") for service in built[dockerfile])
