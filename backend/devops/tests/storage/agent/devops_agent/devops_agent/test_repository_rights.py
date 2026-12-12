from __future__ import annotations

import logging
from typing import List

import pytest

from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.agent.internals.enums import AgentRecord
from erp_devops.storage.bases.database import Database
from erp_models.records.platform.audit.enums import ActorRole
from erp_models.schema.requests.agent.devops_agent.enums import AgentPermission
from tests.storage.agent.devops_agent.helpers import a_right, a_run


class TestDevOpsAgentRepositoryRights:
    """The tests of the rights that the agent repository stores and reads."""

    def ours(self, caplog: pytest.LogCaptureFixture) -> List[logging.LogRecord]:
        """Select the log records that the service itself wrote.

        Args:
            caplog (pytest.LogCaptureFixture): The log capture of the test.

        Returns:
            List[logging.LogRecord]: The captured records whose logger name starts with ``erp_devops``.
        """
        return [record for record in caplog.records if record.name.startswith("erp_devops")]

    async def test_create_right_gives_back_the_right_saved(self, database: Database) -> None:
        """Check that saving a right returns the same right.
        Args:
            database (Database): The open database of the test.
        """
        right = a_right()

        assert await DevOpsAgentRepository(database).create(right) == right

    async def test_a_saved_right_is_read(self, database: Database) -> None:
        """Check that a saved right is read back by its repository and permission.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        right = a_right()
        await repository.create(right)

        assert (
            await repository.read(record=AgentRecord.RIGHT, repository="acme/shop", permission=AgentPermission.CONTENTS)
            == right
        )

    async def test_a_right_never_saved_is_not_found(self, database: Database) -> None:
        """Check that reading a right that was never saved gives ``None``.
        Args:
            database (Database): The open database of the test.
        """
        assert (
            await DevOpsAgentRepository(database).read(
                record=AgentRecord.RIGHT, repository="acme/shop", permission=AgentPermission.CONTENTS
            )
            is None
        )

    async def test_the_last_right_saved_wins_when_it_revokes(self, database: Database) -> None:
        """Check that a grant followed by a revocation reads as not granted.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_right(granted=True, minute=0))
        await repository.create(a_right(granted=False, minute=1))

        found = await repository.read(
            record=AgentRecord.RIGHT, repository="acme/shop", permission=AgentPermission.CONTENTS
        )

        assert found is not None
        assert found.granted is False

    async def test_the_last_right_saved_wins_when_it_grants(self, database: Database) -> None:
        """Check that a revocation followed by a grant reads as granted.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_right(granted=False, minute=0))
        await repository.create(a_right(granted=True, minute=1))

        found = await repository.read(
            record=AgentRecord.RIGHT, repository="acme/shop", permission=AgentPermission.CONTENTS
        )

        assert found is not None
        assert found.granted is True

    async def test_the_last_right_saved_wins_whatever_its_date(self, database: Database) -> None:
        """Check that the right saved last wins even when its change time is earlier than the one before.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_right(granted=False, minute=30))
        await repository.create(a_right(granted=True, minute=1))

        found = await repository.read(
            record=AgentRecord.RIGHT, repository="acme/shop", permission=AgentPermission.CONTENTS
        )

        assert found == a_right(granted=True, minute=1)

    async def test_the_right_keeps_who_changed_it(self, database: Database) -> None:
        """Check that the role that changed a right is kept when it is read.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        right = a_right().model_copy(update={"changed_by": ActorRole.HOSTING_ENGINEER})
        await repository.create(right)

        found = await repository.read(
            record=AgentRecord.RIGHT, repository="acme/shop", permission=AgentPermission.CONTENTS
        )

        assert found is not None
        assert found.changed_by is ActorRole.HOSTING_ENGINEER

    async def test_read_right_judges_one_permission_and_one_repository_only(self, database: Database) -> None:
        """Check that rights of another permission and of another repository are not read as the one asked.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_right(permission=AgentPermission.ISSUES))
        await repository.create(a_right(repository="acme/other"))

        assert (
            await repository.read(record=AgentRecord.RIGHT, repository="acme/shop", permission=AgentPermission.CONTENTS)
            is None
        )

    async def test_the_rights_in_force_are_listed_one_per_permission(self, database: Database) -> None:
        """Check that the list holds the latest right of each permission and not the older ones.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_right(permission=AgentPermission.CONTENTS, granted=True, minute=0))
        await repository.create(a_right(permission=AgentPermission.CONTENTS, granted=False, minute=1))
        await repository.create(a_right(permission=AgentPermission.ISSUES, granted=True, minute=2))

        listed = await repository.list(record=AgentRecord.RIGHT, repository="acme/shop")

        assert [(right.permission, right.granted) for right in listed] == [
            (AgentPermission.CONTENTS, False),
            (AgentPermission.ISSUES, True),
        ]

    async def test_the_rights_are_listed_sorted_by_permission_value(self, database: Database) -> None:
        """Check that the rights are listed in the alphabetical order of their permission value.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        for permission in (AgentPermission.PULL_REQUESTS, AgentPermission.CONTENTS, AgentPermission.ISSUES):
            await repository.create(a_right(permission=permission))

        listed = await repository.list(record=AgentRecord.RIGHT, repository="acme/shop")

        assert [right.permission.value for right in listed] == ["contents", "issues", "pull_requests"]

    async def test_only_the_rights_of_the_repository_asked_are_listed(self, database: Database) -> None:
        """Check that the list leaves out the rights of the other repositories.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_right(repository="acme/shop"))
        await repository.create(a_right(repository="acme/other", permission=AgentPermission.ISSUES))

        listed = await repository.list(record=AgentRecord.RIGHT, repository="acme/other")

        assert [right.permission for right in listed] == [AgentPermission.ISSUES]

    async def test_a_repository_without_rights_lists_none(self, database: Database) -> None:
        """Check that a repository that has no right gives an empty list.
        Args:
            database (Database): The open database of the test.
        """
        assert await DevOpsAgentRepository(database).list(record=AgentRecord.RIGHT, repository="acme/shop") == []

    async def test_rights_are_seen_by_a_new_repository_on_the_same_database(self, database: Database) -> None:
        """Check that a repository built later on the same database lists the right that another one saved.
        Args:
            database (Database): The open database of the test.
        """
        right = a_right()
        await DevOpsAgentRepository(database).create(right)

        assert await DevOpsAgentRepository(database).list(record=AgentRecord.RIGHT, repository="acme/shop") == [right]

    async def test_rights_store_no_run(self, database: Database) -> None:
        """Check that saving a right does not create any run.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)

        await repository.create(a_right())

        assert await repository.list(7) == []

    @pytest.mark.parametrize("operation", ["create_right", "read_right", "list_rights"])
    async def test_the_first_record_of_each_public_method_is_an_info_start_line(
        self, database: Database, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        """Check that the first log record of each right method is an ``INFO`` line that starts with ``Start``.
        Args:
            database (Database): The open database of the test.
            caplog (pytest.LogCaptureFixture): The log capture of the test.
            operation (str): The name of the public method that is called.
        """
        repository = DevOpsAgentRepository(database)

        with caplog.at_level(logging.DEBUG):
            match operation:
                case "create_right":
                    await repository.create(a_right())
                case "read_right":
                    await repository.read(
                        record=AgentRecord.RIGHT, repository="acme/shop", permission=AgentPermission.CONTENTS
                    )
                case _:
                    await repository.list(record=AgentRecord.RIGHT, repository="acme/shop")

        first = self.ours(caplog)[0]
        assert first.levelno == logging.INFO
        assert first.getMessage().startswith("Start ")

    async def test_a_call_without_record_reads_and_lists_the_main_record(self, database: Database) -> None:
        """Check that a read and a list with no ``record`` option work on the runs, not on the rights.

        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        run = a_run("run-1", request=7)
        await repository.create(run)
        await repository.create(a_right())

        assert await repository.read(run.run_id) == run
        assert await repository.list(7) == [run]
