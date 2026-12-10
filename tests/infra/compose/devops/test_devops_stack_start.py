from __future__ import annotations

import json
import shutil
from typing import ClassVar, Dict, Iterator

import pytest

from tests.infra.compose.devops.helpers import DevopsStack


class TestDevopsStackStart:
    RIGHT: ClassVar[Dict[str, str]] = {
        "repository": "gpbcom/SimpleERP",
        "permission": "issues",
        "action": "grant",
        "actor": "maintainer",
    }

    @pytest.fixture(scope="class")
    @classmethod
    def stack(cls, tmp_path_factory: pytest.TempPathFactory) -> Iterator[DevopsStack]:
        if not DevopsStack.docker_runs():
            pytest.skip("docker does not run here.")
        folder = tmp_path_factory.mktemp("devops-secrets")
        stack = DevopsStack(folder)
        stack.write_passwords()
        try:
            stack.up("--build")
            yield stack
        finally:
            stack.remove()
            shutil.rmtree(folder, ignore_errors=True)

    def test_the_service_answers_once_the_stack_is_up(self, stack: DevopsStack) -> None:
        assert json.loads(stack.call("GET", "/v1/health")) == {"status": "ok"}

    def test_a_record_written_is_still_there_once_the_containers_are_replaced(self, stack: DevopsStack) -> None:
        stack.call("POST", "/v1/agent-rights", self.RIGHT)
        stack.up("--force-recreate")
        assert '"issues"' in stack.call("GET", "/v1/agent-rights?repository=gpbcom/SimpleERP")

    def test_the_first_start_created_the_two_limited_users(self, stack: DevopsStack) -> None:
        sql = "select string_agg(rolname, ',' order by rolname) from pg_roles where rolname like 'devops-%'"
        users = stack.compose(
            "exec", "-T", "devops-database", "psql", "-U", "devops-owner", "-d", "devops", "-tA", "-c", sql
        )
        assert users.strip() == "devops-loader,devops-owner,devops-service"
