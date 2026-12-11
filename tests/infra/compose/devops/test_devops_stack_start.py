from __future__ import annotations

import json
import shutil
from typing import ClassVar, Dict, Iterator

import pytest

from tests.infra.compose.devops.helpers import DevopsStack


class TestDevopsStackStart:
    """The tests that start the real ``devops`` stack with Docker Compose.

    Attributes:
        RIGHT (Dict[str, str]): The agent right written by the persistence test.
    """

    RIGHT: ClassVar[Dict[str, str]] = {
        "repository": "gpbcom/SimpleERP",
        "permission": "issues",
        "action": "grant",
        "actor": "maintainer",
    }

    @pytest.fixture(scope="class")
    @classmethod
    def stack(cls, tmp_path_factory: pytest.TempPathFactory) -> Iterator[DevopsStack]:
        """Build and start the stack once for the class, then remove it and its secrets.

        Args:
            tmp_path_factory (pytest.TempPathFactory): The factory of temporary folders.

        Yields:
            DevopsStack: The running stack.
        """
        assert DevopsStack.docker_runs(), "Docker does not run here. These tests start the real stack and need it."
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
        """Check that the health route of the running service answers ``ok``.

        Args:
            stack (DevopsStack): The running stack.
        """
        assert json.loads(stack.call("GET", "/v1/health")) == {"status": "ok"}

    def test_a_record_written_is_still_there_once_the_containers_are_replaced(self, stack: DevopsStack) -> None:
        """Check that an agent right written before the containers are recreated is still read afterwards.

        Args:
            stack (DevopsStack): The running stack.
        """
        stack.call("POST", "/v1/agent-rights", self.RIGHT)
        stack.up("--force-recreate")
        assert '"issues"' in stack.call("GET", "/v1/agent-rights?repository=gpbcom/SimpleERP")

    def test_the_first_start_created_the_two_limited_users(self, stack: DevopsStack) -> None:
        """Check that the database holds the loader, owner and service roles.

        Args:
            stack (DevopsStack): The running stack.
        """
        sql = "select string_agg(rolname, ',' order by rolname) from pg_roles where rolname like 'devops-%'"
        users = stack.compose(
            "exec", "-T", "devops-database", "psql", "-U", "devops-owner", "-d", "devops", "-tA", "-c", sql
        )
        assert users.strip() == "devops-loader,devops-owner,devops-service"

    def test_the_database_provider_is_builtin_and_its_locale_c_utf_8(self, stack: DevopsStack) -> None:
        """Check that the database uses the builtin locale provider with the ``C.UTF-8`` locale.

        Args:
            stack (DevopsStack): The running stack.
        """
        sql = "select datlocprovider::text || ',' || datlocale from pg_database where datname = 'devops'"
        found = stack.compose(
            "exec", "-T", "devops-database", "psql", "-U", "devops-owner", "-d", "devops", "-tA", "-c", sql
        )
        assert found.strip() == "b,C.UTF-8"
