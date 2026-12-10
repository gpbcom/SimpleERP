from __future__ import annotations

from typing import ClassVar, Dict, List, Set, cast

import pytest
from pydantic import JsonValue

from tests.infra.compose.images.helpers import COMPOSE, services


class TestLaptopProfile:
    OWN_KEYS: ClassVar[Set[str]] = {"profiles", "ports", "networks", "depends_on"}
    LAPTOP: ClassVar[Dict[str, Dict[str, JsonValue]]] = services(COMPOSE, "laptop")
    SERVER: ClassVar[Dict[str, Dict[str, JsonValue]]] = services(COMPOSE, "server")

    def test_it_starts_the_services_of_the_one_server_profile(self) -> None:
        assert sorted(name.removesuffix("-laptop") for name in self.LAPTOP) == sorted(self.SERVER)

    @pytest.mark.parametrize("name", ["platform", "backoffice"])
    def test_a_service_differs_from_the_one_server_profile_by_its_wiring_only(self, name: str) -> None:
        laptop = {key: value for key, value in self.LAPTOP[f"{name}-laptop"].items() if key not in self.OWN_KEYS}
        assert laptop == {key: value for key, value in self.SERVER[name].items() if key not in self.OWN_KEYS}

    def test_the_back_office_reaches_the_platform_by_its_one_server_name(self) -> None:
        assert self.LAPTOP["platform-laptop"]["networks"] == {"default": {"aliases": ["platform"]}}

    def test_every_published_port_is_bound_to_the_loopback_address(self) -> None:
        ports = [port for service in self.LAPTOP.values() for port in cast(List[str], service.get("ports", []))]
        assert ports
        assert all(port.startswith("127.0.0.1:") for port in ports), ports
