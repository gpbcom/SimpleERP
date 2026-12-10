from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, List, cast

import pytest

from tests.infra.compose.images.helpers import COMPOSE, ROOT, is_hosted, services
from tests.infra.compose.profiles.helpers import compose, docker_available, sandbox


class TestProfiles:
    STACKS: ClassVar[Dict[str, List[str]]] = {
        "server": ["backoffice", "platform", "postgres"],
        "laptop": ["backoffice-laptop", "platform-laptop", "postgres"],
        "devops": ["devops", "devops-console", "devops-database"],
    }

    def test_the_folder_holds_one_compose_file(self) -> None:
        assert sorted((ROOT / "infra").rglob("*compose*.y*ml")) == [COMPOSE]

    def test_every_service_has_a_profile(self) -> None:
        assert all(service.get("profiles") for service in services(COMPOSE).values())

    def test_a_service_of_the_hosted_edition_is_in_the_devops_profile_alone(self) -> None:
        hosted = [service for service in services(COMPOSE).values() if is_hosted(service)]
        assert hosted
        assert all(cast(List[str], service["profiles"]) == ["devops"] for service in hosted)

    @pytest.mark.parametrize("profile", sorted(STACKS))
    def test_docker_compose_starts_the_services_of_the_profile(self, tmp_path: Path, profile: str) -> None:
        if not docker_available():
            pytest.skip("docker compose is not installed")
        listed = compose(sandbox(tmp_path), [profile], "config", "--services")
        assert listed.returncode == 0, listed.stderr
        assert sorted(listed.stdout.split()) == self.STACKS[profile]
