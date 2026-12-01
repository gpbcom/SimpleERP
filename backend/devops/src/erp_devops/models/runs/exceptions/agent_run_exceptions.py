from __future__ import annotations


class SEInvalidAgentRunException(Exception):
    """Exception raised when an invalid AgentRun is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEAgentRunInvalidCostUsd(SEInvalidAgentRunException):
    """Exception raised when an invalid ``cost_usd`` is provided."""


class SEAgentRunInvalidCustomerRef(SEInvalidAgentRunException):
    """Exception raised when an invalid ``customer_ref`` is provided."""


class SEAgentRunInvalidEndedAt(SEInvalidAgentRunException):
    """Exception raised when an invalid ``ended_at`` is provided."""


class SEAgentRunInvalidInputTokens(SEInvalidAgentRunException):
    """Exception raised when an invalid ``input_tokens`` is provided."""


class SEAgentRunInvalidOutputTokens(SEInvalidAgentRunException):
    """Exception raised when an invalid ``output_tokens`` is provided."""


class SEAgentRunInvalidReads(SEInvalidAgentRunException):
    """Exception raised when an invalid ``reads`` is provided."""


class SEAgentRunInvalidRepository(SEInvalidAgentRunException):
    """Exception raised when an invalid ``repository`` is provided."""


class SEAgentRunInvalidRequest(SEInvalidAgentRunException):
    """Exception raised when an invalid ``request`` is provided."""


class SEAgentRunInvalidRunId(SEInvalidAgentRunException):
    """Exception raised when an invalid ``run_id`` is provided."""


class SEAgentRunInvalidStartedAt(SEInvalidAgentRunException):
    """Exception raised when an invalid ``started_at`` is provided."""


class SEAgentRunInvalidTurns(SEInvalidAgentRunException):
    """Exception raised when an invalid ``turns`` is provided."""


class SEAgentRunInvalidWorkflow(SEInvalidAgentRunException):
    """Exception raised when an invalid ``workflow`` is provided."""


class SEAgentRunInvalidWrites(SEInvalidAgentRunException):
    """Exception raised when an invalid ``writes`` is provided."""
