from __future__ import annotations

from collections import Counter
from pathlib import Path
from typing import ClassVar, List, Tuple

import pytest

from erp_devops.api.app import AppFactory
from erp_models.catalogs.assistant.tool.catalog import AssistantToolCatalog
from erp_models.catalogs.assistant.tool.enums import ToolEffect
from erp_models.configuration.platform.devops import DevOpsConfig


class TestCatalog:
    """Tests of Catalog."""

    PATH: ClassVar[Path] = Path(__file__).resolve().parents[5] / "conf" / "catalogs" / "assistant-tools.yaml"
    METHODS: ClassVar[Tuple[str, ...]] = ("get", "put", "post", "delete", "patch")
    EXCLUDED: ClassVar[List[str]] = ["GET /v1/health", "POST /v1/request-statuses/github-events"]
    READERS: ClassVar[List[str]] = ["owner", "administrator"]
    PINNED: ClassVar[List[Tuple[str, str, str, List[str], ToolEffect]]] = [
        ("request-report", "POST", "/v1/intake/requests", READERS, ToolEffect.WRITE),
        ("request-notice-list", "GET", "/v1/request-statuses/notices", READERS, ToolEffect.READ),
        ("request-status-list", "GET", "/v1/request-statuses", READERS, ToolEffect.READ),
        ("request-status-get", "GET", "/v1/request-statuses/{request_id}", READERS, ToolEffect.READ),
        (
            "request-factory-offer",
            "POST",
            "/v1/request-statuses/{request_id}/factory-offer",
            ["maintainer"],
            ToolEffect.WRITE,
        ),
        ("request-comment-list", "GET", "/v1/request-statuses/{request_id}/comments", READERS, ToolEffect.READ),
        ("request-comment-add", "POST", "/v1/request-statuses/{request_id}/comments", READERS, ToolEffect.WRITE),
        ("request-rating-give", "PUT", "/v1/request-statuses/{request_id}/rating", ["owner"], ToolEffect.WRITE),
        (
            "request-factory-offer-get",
            "GET",
            "/v1/request-statuses/{request_id}/factory-offer",
            READERS,
            ToolEffect.READ,
        ),
        (
            "request-factory-offer-choose",
            "POST",
            "/v1/request-statuses/{request_id}/factory-offer/choice",
            ["owner"],
            ToolEffect.WRITE,
        ),
        ("request-vote-company-list", "GET", "/v1/request-votes", READERS, ToolEffect.READ),
        ("request-vote-list", "GET", "/v1/request-votes/public", READERS, ToolEffect.READ),
        ("request-vote-cast", "POST", "/v1/request-votes", READERS, ToolEffect.WRITE),
        ("request-vote-withdraw", "DELETE", "/v1/request-votes/{request_id}", READERS, ToolEffect.IRREVERSIBLE),
    ]

    def operations(self) -> List[str]:
        """Provide operations.

        Returns:
            The result.
        """
        paths = AppFactory(DevOpsConfig()).build().openapi()["paths"]
        return [f"{method.upper()} {path}" for path, item in paths.items() for method in item if method in self.METHODS]

    def test_the_catalogue_file_loads(self) -> None:
        """Check that the catalogue file loads."""
        catalog = AssistantToolCatalog.load(self.PATH)
        assert len(catalog.tools) > 0

    def test_every_operation_is_exactly_one_tool_or_one_excluded_entry(self) -> None:
        """Check that every operation is exactly one tool or one excluded entry."""
        catalog = AssistantToolCatalog.load(self.PATH)
        covered = [tool.operation for tool in catalog.tools] + list(catalog.excluded)
        assert [operation for operation, count in Counter(covered).items() if count > 1] == []
        assert sorted(covered) == sorted(self.operations())

    def test_the_tool_names_are_unique_and_in_kebab_case(self) -> None:
        """Check that the tool names are unique and in kebab case."""
        names = [tool.name for tool in AssistantToolCatalog.load(self.PATH).tools]
        assert len(names) == len(set(names))
        assert all(name == name.lower() and "_" not in name and " " not in name for name in names)

    def test_only_the_health_check_and_the_github_events_are_excluded(self) -> None:
        """Check that only the health check and the github events are excluded."""
        assert sorted(AssistantToolCatalog.load(self.PATH).excluded) == self.EXCLUDED

    @pytest.mark.parametrize(
        ("method", "effect"),
        [
            ("GET", ToolEffect.READ),
            ("DELETE", ToolEffect.IRREVERSIBLE),
            ("POST", ToolEffect.WRITE),
            ("PUT", ToolEffect.WRITE),
            ("PATCH", ToolEffect.WRITE),
        ],
    )
    def test_the_effect_of_a_tool_follows_its_method(self, method: str, effect: ToolEffect) -> None:
        """Check that the effect of a tool follows its method.

        Args:
            method (str): The method.
            effect (ToolEffect): The effect.
        """
        tools = [tool for tool in AssistantToolCatalog.load(self.PATH).tools if tool.method == method]
        assert {tool.effect for tool in tools} <= {effect}

    @pytest.mark.parametrize(("name", "method", "path", "roles", "effect"), PINNED)
    def test_a_pinned_tool_has_its_method_path_roles_and_effect(
        self, name: str, method: str, path: str, roles: List[str], effect: ToolEffect
    ) -> None:
        """Check that a pinned tool has its method path roles and effect.

        Args:
            name (str): The name.
            method (str): The method.
            path (str): The path.
            roles (List[str]): The roles.
            effect (ToolEffect): The effect.
        """
        tool = AssistantToolCatalog.load(self.PATH).tool(name)
        assert tool is not None
        assert (tool.method, tool.path, list(tool.roles), tool.effect) == (method, path, roles, effect)

    def test_a_tool_is_listed_only_for_the_roles_it_takes(self) -> None:
        """Check that a tool is listed only for the roles it takes."""
        names = [tool.name for tool in AssistantToolCatalog.load(self.PATH).tools_for("owner")]
        assert "request-vote-cast" in names
        assert "request-factory-offer" not in names
