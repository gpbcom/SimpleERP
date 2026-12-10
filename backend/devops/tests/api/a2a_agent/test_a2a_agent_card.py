from __future__ import annotations

import logging
from typing import Dict, List

import pytest
from fastapi import FastAPI
from pydantic import JsonValue
from starlette.testclient import TestClient

from erp_devops.api.a2a_agent.a2a_agent import A2aAgent
from erp_devops.api.tool_runner.tool_runner import ToolRunner
from erp_models.catalogs.assistant.tool.catalog import AssistantToolCatalog
from erp_models.schema.responses.agent.card import A2aAgentCard
from tests.api.a2a_agent.helpers import CATALOG_PATH, records_of


class TestA2aAgentCard:
    PATH = "/a2a/.well-known/agent-card.json"

    def card(self, client: TestClient) -> Dict[str, JsonValue]:
        response = client.get(self.PATH)
        assert response.status_code == 200
        card: Dict[str, JsonValue] = response.json()
        return card

    def skills(self, client: TestClient) -> List[Dict[str, JsonValue]]:
        skills = self.card(client)["skills"]
        assert isinstance(skills, list)
        return [skill for skill in skills if isinstance(skill, dict)]

    def test_the_card_states_the_protocol_version(self, client: TestClient) -> None:
        assert self.card(client)["protocolVersion"] == "0.3.0"

    def test_the_card_url_ends_with_the_mount_path(self, client: TestClient) -> None:
        assert str(self.card(client)["url"]).endswith("/a2a/")

    def test_the_card_has_one_skill_per_catalogue_tool_with_its_effect_as_tag(self, client: TestClient) -> None:
        catalog = AssistantToolCatalog.load(CATALOG_PATH)
        assert [(skill["id"], skill["tags"]) for skill in self.skills(client)] == [
            (tool.name, [tool.effect.value]) for tool in catalog.tools
        ]

    def test_the_card_holds_the_request_status_and_vote_skills(self, client: TestClient) -> None:
        names = {skill["id"] for skill in self.skills(client)}
        assert {"request-status-get", "request-vote-cast"} <= names

    def test_the_agent_returns_a_card_model_with_one_skill_per_tool(self, application: FastAPI) -> None:
        catalog = AssistantToolCatalog.load(CATALOG_PATH)
        card = A2aAgent(ToolRunner(application, catalog)).card("http://x/a2a/")
        assert isinstance(card, A2aAgentCard)
        assert card.root["protocolVersion"] == "0.3.0"
        assert card.root["name"]
        assert card.root["url"] == "http://x/a2a/"
        skills = card.root["skills"]
        assert isinstance(skills, list)
        assert len(skills) == len(catalog.tools)

    def test_the_card_is_served_after_a_start_record_at_info(
        self, client: TestClient, caplog: pytest.LogCaptureFixture
    ) -> None:
        with caplog.at_level(logging.DEBUG):
            caplog.clear()
            client.get(self.PATH)
        records = records_of(caplog)
        assert records
        assert records[0].levelno == logging.INFO
        assert records[0].getMessage().startswith("Start ")
