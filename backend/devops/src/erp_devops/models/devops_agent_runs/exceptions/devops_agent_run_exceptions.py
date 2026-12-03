from __future__ import annotations


class SEInvalidDevopsAgentRunException(Exception):
    """Exception raised when an invalid DevopsAgentRun is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEDevopsAgentRunInvalidApprovedFirstTime(SEInvalidDevopsAgentRunException):
    """Exception raised when an invalid ``approved_first_time`` is provided."""


class SEDevopsAgentRunInvalidCandidatesRejected(SEInvalidDevopsAgentRunException):
    """Exception raised when an invalid ``candidates_rejected`` is provided."""


class SEDevopsAgentRunInvalidCostUsd(SEInvalidDevopsAgentRunException):
    """Exception raised when an invalid ``cost_usd`` is provided."""


class SEDevopsAgentRunInvalidCustomerRef(SEInvalidDevopsAgentRunException):
    """Exception raised when an invalid ``customer_ref`` is provided."""


class SEDevopsAgentRunInvalidEndedAt(SEInvalidDevopsAgentRunException):
    """Exception raised when an invalid ``ended_at`` is provided."""


class SEDevopsAgentRunInvalidFirstCandidatePassed(SEInvalidDevopsAgentRunException):
    """Exception raised when an invalid ``first_candidate_passed`` is provided."""


class SEDevopsAgentRunInvalidInputTokens(SEInvalidDevopsAgentRunException):
    """Exception raised when an invalid ``input_tokens`` is provided."""


class SEDevopsAgentRunInvalidOutputTokens(SEInvalidDevopsAgentRunException):
    """Exception raised when an invalid ``output_tokens`` is provided."""


class SEDevopsAgentRunInvalidReads(SEInvalidDevopsAgentRunException):
    """Exception raised when an invalid ``reads`` is provided."""


class SEDevopsAgentRunInvalidReleasedAt(SEInvalidDevopsAgentRunException):
    """Exception raised when an invalid ``released_at`` is provided."""


class SEDevopsAgentRunInvalidRepository(SEInvalidDevopsAgentRunException):
    """Exception raised when an invalid ``repository`` is provided."""


class SEDevopsAgentRunInvalidRequest(SEInvalidDevopsAgentRunException):
    """Exception raised when an invalid ``request`` is provided."""


class SEDevopsAgentRunInvalidRequestedAt(SEInvalidDevopsAgentRunException):
    """Exception raised when an invalid ``requested_at`` is provided."""


class SEDevopsAgentRunInvalidRevision(SEInvalidDevopsAgentRunException):
    """Exception raised when an invalid ``revision`` is provided."""


class SEDevopsAgentRunInvalidRunId(SEInvalidDevopsAgentRunException):
    """Exception raised when an invalid ``run_id`` is provided."""


class SEDevopsAgentRunInvalidSpecChecksPassed(SEInvalidDevopsAgentRunException):
    """Exception raised when an invalid ``spec_checks_passed`` is provided."""


class SEDevopsAgentRunInvalidSpecChecksRun(SEInvalidDevopsAgentRunException):
    """Exception raised when an invalid ``spec_checks_run`` is provided."""


class SEDevopsAgentRunInvalidStartedAt(SEInvalidDevopsAgentRunException):
    """Exception raised when an invalid ``started_at`` is provided."""


class SEDevopsAgentRunInvalidTurns(SEInvalidDevopsAgentRunException):
    """Exception raised when an invalid ``turns`` is provided."""


class SEDevopsAgentRunInvalidUserTicketAt(SEInvalidDevopsAgentRunException):
    """Exception raised when an invalid ``user_ticket_at`` is provided."""


class SEDevopsAgentRunInvalidWorkKind(SEInvalidDevopsAgentRunException):
    """Exception raised when an invalid ``work_kind`` is provided."""


class SEDevopsAgentRunInvalidWorkflow(SEInvalidDevopsAgentRunException):
    """Exception raised when an invalid ``workflow`` is provided."""


class SEDevopsAgentRunInvalidWrites(SEInvalidDevopsAgentRunException):
    """Exception raised when an invalid ``writes`` is provided."""
