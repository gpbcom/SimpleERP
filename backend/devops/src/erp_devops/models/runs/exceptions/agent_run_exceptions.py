from __future__ import annotations


class SEInvalidAgentRunException(Exception):
    """Exception raised when an invalid AgentRun is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEAgentRunInvalidApprovedFirstTime(SEInvalidAgentRunException):
    """Exception raised when an invalid ``approved_first_time`` is provided."""


class SEAgentRunInvalidCandidatesRejected(SEInvalidAgentRunException):
    """Exception raised when an invalid ``candidates_rejected`` is provided."""


class SEAgentRunInvalidCostUsd(SEInvalidAgentRunException):
    """Exception raised when an invalid ``cost_usd`` is provided."""


class SEAgentRunInvalidCustomerRef(SEInvalidAgentRunException):
    """Exception raised when an invalid ``customer_ref`` is provided."""


class SEAgentRunInvalidEndedAt(SEInvalidAgentRunException):
    """Exception raised when an invalid ``ended_at`` is provided."""


class SEAgentRunInvalidFirstCandidatePassed(SEInvalidAgentRunException):
    """Exception raised when an invalid ``first_candidate_passed`` is provided."""


class SEAgentRunInvalidInputTokens(SEInvalidAgentRunException):
    """Exception raised when an invalid ``input_tokens`` is provided."""


class SEAgentRunInvalidOutputTokens(SEInvalidAgentRunException):
    """Exception raised when an invalid ``output_tokens`` is provided."""


class SEAgentRunInvalidReads(SEInvalidAgentRunException):
    """Exception raised when an invalid ``reads`` is provided."""


class SEAgentRunInvalidReleasedAt(SEInvalidAgentRunException):
    """Exception raised when an invalid ``released_at`` is provided."""


class SEAgentRunInvalidRepository(SEInvalidAgentRunException):
    """Exception raised when an invalid ``repository`` is provided."""


class SEAgentRunInvalidRequest(SEInvalidAgentRunException):
    """Exception raised when an invalid ``request`` is provided."""


class SEAgentRunInvalidRequestedAt(SEInvalidAgentRunException):
    """Exception raised when an invalid ``requested_at`` is provided."""


class SEAgentRunInvalidRevision(SEInvalidAgentRunException):
    """Exception raised when an invalid ``revision`` is provided."""


class SEAgentRunInvalidRunId(SEInvalidAgentRunException):
    """Exception raised when an invalid ``run_id`` is provided."""


class SEAgentRunInvalidSpecChecksPassed(SEInvalidAgentRunException):
    """Exception raised when an invalid ``spec_checks_passed`` is provided."""


class SEAgentRunInvalidSpecChecksRun(SEInvalidAgentRunException):
    """Exception raised when an invalid ``spec_checks_run`` is provided."""


class SEAgentRunInvalidStartedAt(SEInvalidAgentRunException):
    """Exception raised when an invalid ``started_at`` is provided."""


class SEAgentRunInvalidTurns(SEInvalidAgentRunException):
    """Exception raised when an invalid ``turns`` is provided."""


class SEAgentRunInvalidUserTicketAt(SEInvalidAgentRunException):
    """Exception raised when an invalid ``user_ticket_at`` is provided."""


class SEAgentRunInvalidWorkKind(SEInvalidAgentRunException):
    """Exception raised when an invalid ``work_kind`` is provided."""


class SEAgentRunInvalidWorkflow(SEInvalidAgentRunException):
    """Exception raised when an invalid ``workflow`` is provided."""


class SEAgentRunInvalidWrites(SEInvalidAgentRunException):
    """Exception raised when an invalid ``writes`` is provided."""
