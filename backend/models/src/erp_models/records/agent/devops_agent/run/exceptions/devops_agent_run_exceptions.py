from __future__ import annotations


class SEInvalidDevOpsAgentRunException(Exception):
    """Exception raised when an invalid DevOpsAgentRun is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEDevOpsAgentRunInvalidApprovedFirstTime(SEInvalidDevOpsAgentRunException):
    """Exception raised when an invalid ``approved_first_time`` is provided."""


class SEDevOpsAgentRunInvalidCandidatesRejected(SEInvalidDevOpsAgentRunException):
    """Exception raised when an invalid ``candidates_rejected`` is provided."""


class SEDevOpsAgentRunInvalidCostUsd(SEInvalidDevOpsAgentRunException):
    """Exception raised when an invalid ``cost_usd`` is provided."""


class SEDevOpsAgentRunInvalidCustomerRef(SEInvalidDevOpsAgentRunException):
    """Exception raised when an invalid ``customer_ref`` is provided."""


class SEDevOpsAgentRunInvalidEndedAt(SEInvalidDevOpsAgentRunException):
    """Exception raised when an invalid ``ended_at`` is provided."""


class SEDevOpsAgentRunInvalidFirstCandidatePassed(SEInvalidDevOpsAgentRunException):
    """Exception raised when an invalid ``first_candidate_passed`` is provided."""


class SEDevOpsAgentRunInvalidInputTokens(SEInvalidDevOpsAgentRunException):
    """Exception raised when an invalid ``input_tokens`` is provided."""


class SEDevOpsAgentRunInvalidOutputTokens(SEInvalidDevOpsAgentRunException):
    """Exception raised when an invalid ``output_tokens`` is provided."""


class SEDevOpsAgentRunInvalidReads(SEInvalidDevOpsAgentRunException):
    """Exception raised when an invalid ``reads`` is provided."""


class SEDevOpsAgentRunInvalidReleasedAt(SEInvalidDevOpsAgentRunException):
    """Exception raised when an invalid ``released_at`` is provided."""


class SEDevOpsAgentRunInvalidRepository(SEInvalidDevOpsAgentRunException):
    """Exception raised when an invalid ``repository`` is provided."""


class SEDevOpsAgentRunInvalidRequest(SEInvalidDevOpsAgentRunException):
    """Exception raised when an invalid ``request`` is provided."""


class SEDevOpsAgentRunInvalidRequestedAt(SEInvalidDevOpsAgentRunException):
    """Exception raised when an invalid ``requested_at`` is provided."""


class SEDevOpsAgentRunInvalidRevision(SEInvalidDevOpsAgentRunException):
    """Exception raised when an invalid ``revision`` is provided."""


class SEDevOpsAgentRunInvalidRunId(SEInvalidDevOpsAgentRunException):
    """Exception raised when an invalid ``run_id`` is provided."""


class SEDevOpsAgentRunInvalidSpecChecksPassed(SEInvalidDevOpsAgentRunException):
    """Exception raised when an invalid ``spec_checks_passed`` is provided."""


class SEDevOpsAgentRunInvalidSpecChecksRun(SEInvalidDevOpsAgentRunException):
    """Exception raised when an invalid ``spec_checks_run`` is provided."""


class SEDevOpsAgentRunInvalidStartedAt(SEInvalidDevOpsAgentRunException):
    """Exception raised when an invalid ``started_at`` is provided."""


class SEDevOpsAgentRunInvalidTurns(SEInvalidDevOpsAgentRunException):
    """Exception raised when an invalid ``turns`` is provided."""


class SEDevOpsAgentRunInvalidUserTicketAt(SEInvalidDevOpsAgentRunException):
    """Exception raised when an invalid ``user_ticket_at`` is provided."""


class SEDevOpsAgentRunInvalidWorkKind(SEInvalidDevOpsAgentRunException):
    """Exception raised when an invalid ``work_kind`` is provided."""


class SEDevOpsAgentRunInvalidWorkflow(SEInvalidDevOpsAgentRunException):
    """Exception raised when an invalid ``workflow`` is provided."""


class SEDevOpsAgentRunInvalidWrites(SEInvalidDevOpsAgentRunException):
    """Exception raised when an invalid ``writes`` is provided."""
