from __future__ import annotations

from datetime import datetime, timedelta
from pathlib import Path

from erp_devops.service.request.status import RequestStatusService
from erp_devops.storage.request.request import RequestRepository
from erp_models.configuration.request.intake import IntakeConfig
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.request.enums import RequestKind, RequestState
from erp_models.records.request.intake.bug_or_feature_request import BugOrFeatureRequest
from erp_models.records.request.intake.record import IntakeRecord
from erp_models.records.request.status import RequestStatus
from erp_models.schema.requests.request.intake.enums import IntakeRoute
from erp_models.schema.requests.request.intake.submission import IntakeSubmission


class Decliner:
    def __init__(
        self,
        intake: IntakeConfig,
        statuses: RequestStatusService,
        company: str,
        reporter: str,
        title: str,
        reason: str,
        declined_at: datetime,
    ) -> None:
        self.intake = intake
        self.statuses = statuses
        self.company = company
        self.reporter = reporter
        self.title = title
        self.reason = reason
        self.declined_at = declined_at

    async def __call__(self, request: int) -> RequestStatus:
        submission = IntakeSubmission(
            submission_id=RecordId(value=f"sub-{request}"),
            request=BugOrFeatureRequest(
                company=CompanyId(value=self.company), reporter=self.reporter, kind=RequestKind.FEATURE, text=self.title
            ),
        )
        record = IntakeRecord(submission=submission, route=IntakeRoute.PUBLIC_ISSUE, ticket_number=request, filed=True)
        await RequestRepository(Path(self.intake.records_dir)).create(record)
        change = RequestStatus(
            request=request,
            status=RequestState.DECLINED,
            reason=self.reason,
            title=self.title,
            changed_at=self.declined_at + timedelta(minutes=request),
        )
        return await self.statuses.create(change)
