from __future__ import annotations

import logging
from typing import List

import pytest

from erp_devops.service.agent.devops_agent import DevOpsAgentService
from erp_devops.service.agent.exceptions import SEDevOpsAgentRightForbiddenError
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.run.enums import ReadTarget, WriteKind
from erp_models.records.agent.devops_agent.run.read import DevOpsAgentRead
from erp_models.records.platform.audit.enums import ActorRole
from erp_models.schema.requests.agent.devops_agent.enums import AgentPermission, RightAction
from erp_models.schema.requests.agent.devops_agent.right_change import RightChange
from erp_models.schema.requests.github.read.read import ReadRequest
from tests.service.agent.devops_agent.helpers import (
    OTHER_CUSTOMER,
    REPOSITORY,
    RUN_CUSTOMER,
    a_right,
    a_run,
    file_reads,
)

FORBIDDEN = (
    AgentPermission.MERGE,
    AgentPermission.DEPLOY,
    AgentPermission.SET_READY,
    AgentPermission.REMOVE_APPROVAL_LABEL,
)


class TestDevOpsAgentServiceLogs:
    def normalised(self, text: str) -> str:
        return text.replace("-", " ").replace("_", " ").lower()

    def other_info_lines(self, caplog: pytest.LogCaptureFixture) -> List[str]:
        return [
            record.getMessage()
            for record in caplog.records
            if record.levelno == logging.INFO and not record.getMessage().startswith("Start ")
        ]

    def a_right_change(self, permission: AgentPermission) -> RightChange:
        return RightChange(
            repository=REPOSITORY, permission=permission, action=RightAction.GRANT, actor=ActorRole.HOSTING_ENGINEER
        )

    def a_read_request(self, target: ReadTarget) -> ReadRequest:
        return ReadRequest(
            run_id=RecordId(value="run-0001"),
            repository=REPOSITORY,
            request=313,
            run_customer_ref=RUN_CUSTOMER,
            target=target,
            reference="copy-b",
            target_customer_ref=OTHER_CUSTOMER if target is ReadTarget.MASKED_COPY else None,
        )

    async def operate(self, service: DevOpsAgentService, operation: str) -> None:
        match operation:
            case "decide_read":
                await service.decide_read(REPOSITORY, RUN_CUSTOMER, ReadTarget.REPOSITORY, None)
            case "decide_write":
                await service.decide_write(REPOSITORY, WriteKind.BRANCH)
            case "authorise":
                await service.authorise(self.a_read_request(ReadTarget.REPOSITORY))
            case "get":
                await service.get(RecordId(value="run-0001"))
            case "create":
                await service.create(a_run())
            case "update":
                await service.update(RecordId(value="run-0001"), NoPayload())
            case "delete":
                await service.delete(RecordId(value="run-0001"))
            case "list":
                await service.list(313)
            case "rights":
                await service.rights(REPOSITORY)
            case "right":
                await service.right((REPOSITORY, AgentPermission.ISSUES))
            case _:
                await service.change_right(self.a_right_change(AgentPermission.ISSUES))

    @pytest.mark.parametrize(
        "operation",
        ["decide_read", "decide_write", "authorise", "get", "create", "list", "rights", "right", "change_right"],
    )
    async def test_the_first_record_of_each_public_method_is_an_info_start_line(
        self, caplog: pytest.LogCaptureFixture, run_service: DevOpsAgentService, operation: str
    ) -> None:
        with caplog.at_level(logging.DEBUG):
            await self.operate(run_service, operation)

        assert caplog.records[0].levelno == logging.INFO
        assert caplog.records[0].getMessage().startswith("Start ")

    @pytest.mark.parametrize("operation", ["update", "delete"])
    async def test_an_unsupported_operation_starts_with_an_info_line_then_is_refused(
        self, caplog: pytest.LogCaptureFixture, run_service: DevOpsAgentService, operation: str
    ) -> None:
        with caplog.at_level(logging.DEBUG), pytest.raises(SEOperationNotSupportedError):
            await self.operate(run_service, operation)

        assert caplog.records[0].levelno == logging.INFO
        assert caplog.records[0].getMessage().startswith("Start ")

    @pytest.mark.parametrize("target", [ReadTarget.REPOSITORY, ReadTarget.SPECS, ReadTarget.MASKED_COPY])
    async def test_each_branch_of_a_read_decision_logs_one_info_line_naming_it(
        self, caplog: pytest.LogCaptureFixture, run_service: DevOpsAgentService, target: ReadTarget
    ) -> None:
        customer = OTHER_CUSTOMER if target is ReadTarget.MASKED_COPY else None

        with caplog.at_level(logging.DEBUG):
            await run_service.decide_read(REPOSITORY, RUN_CUSTOMER, target, customer)

        [line] = self.other_info_lines(caplog)
        assert self.normalised(target.value) in self.normalised(line)

    @pytest.mark.parametrize("kind", list(WriteKind))
    async def test_each_branch_of_the_permission_choice_logs_one_info_line_naming_it(
        self, caplog: pytest.LogCaptureFixture, run_service: DevOpsAgentService, kind: WriteKind
    ) -> None:
        with caplog.at_level(logging.DEBUG):
            await run_service.decide_write(REPOSITORY, kind)

        assert self.normalised(kind.value) in self.normalised(" ".join(self.other_info_lines(caplog)))

    @pytest.mark.parametrize("permission", [AgentPermission.CONTENTS, AgentPermission.ISSUES])
    async def test_the_branch_of_an_allowed_permission_logs_one_info_line_naming_it(
        self, caplog: pytest.LogCaptureFixture, run_service: DevOpsAgentService, permission: AgentPermission
    ) -> None:
        with caplog.at_level(logging.DEBUG):
            await run_service.change_right(self.a_right_change(permission))

        assert self.normalised(permission.value) in self.normalised(" ".join(self.other_info_lines(caplog)))

    @pytest.mark.parametrize("permission", FORBIDDEN)
    async def test_the_branch_of_a_forbidden_permission_logs_one_info_line_naming_it(
        self, caplog: pytest.LogCaptureFixture, run_service: DevOpsAgentService, permission: AgentPermission
    ) -> None:
        with caplog.at_level(logging.DEBUG), pytest.raises(SEDevOpsAgentRightForbiddenError):
            await run_service.change_right(self.a_right_change(permission))

        assert self.normalised(permission.value) in self.normalised(" ".join(self.other_info_lines(caplog)))

    async def test_no_message_holds_a_customer_reference_or_the_content_of_a_read(
        self,
        caplog: pytest.LogCaptureFixture,
        run_service: DevOpsAgentService,
        devops_agent_repository: DevOpsAgentRepository,
    ) -> None:
        await devops_agent_repository.create_right(a_right(AgentPermission.MASKED_COPY_READ))
        reads = [
            *file_reads(1),
            DevOpsAgentRead(target=ReadTarget.MASKED_COPY, reference="copy-b", customer_ref=OTHER_CUSTOMER),
        ]

        with caplog.at_level(logging.DEBUG):
            await run_service.create(a_run(reads=reads, customer_ref=RUN_CUSTOMER))
            await run_service.authorise(self.a_read_request(ReadTarget.MASKED_COPY))

        assert RUN_CUSTOMER.value not in caplog.text
        assert OTHER_CUSTOMER.value not in caplog.text
        assert "src/file_0.py" not in caplog.text
