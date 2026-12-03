from __future__ import annotations


class SEInvalidEvaluationCaseException(Exception):
    """Exception raised when an invalid EvaluationCase is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEEvaluationCaseInvalidApprovedFirstTime(SEInvalidEvaluationCaseException):
    """Exception raised when an invalid ``approved_first_time`` is provided."""


class SEEvaluationCaseInvalidCandidateCommitsRejected(SEInvalidEvaluationCaseException):
    """Exception raised when an invalid ``candidate_commits_rejected`` is provided."""


class SEEvaluationCaseInvalidFirstCandidatePassed(SEInvalidEvaluationCaseException):
    """Exception raised when an invalid ``first_candidate_passed`` is provided."""


class SEEvaluationCaseInvalidKind(SEInvalidEvaluationCaseException):
    """Exception raised when an invalid ``kind`` is provided."""


class SEEvaluationCaseInvalidReleasedAt(SEInvalidEvaluationCaseException):
    """Exception raised when an invalid ``released_at`` is provided."""


class SEEvaluationCaseInvalidRequestId(SEInvalidEvaluationCaseException):
    """Exception raised when an invalid ``request_id`` is provided."""


class SEEvaluationCaseInvalidRequestedAt(SEInvalidEvaluationCaseException):
    """Exception raised when an invalid ``requested_at`` is provided."""


class SEEvaluationCaseInvalidRevisionRuns(SEInvalidEvaluationCaseException):
    """Exception raised when an invalid ``revision_runs`` is provided."""


class SEEvaluationCaseInvalidSpecChecksPassed(SEInvalidEvaluationCaseException):
    """Exception raised when an invalid ``spec_checks_passed`` is provided."""


class SEEvaluationCaseInvalidSpecChecksRun(SEInvalidEvaluationCaseException):
    """Exception raised when an invalid ``spec_checks_run`` is provided."""


class SEEvaluationCaseInvalidUserTicketAt(SEInvalidEvaluationCaseException):
    """Exception raised when an invalid ``user_ticket_at`` is provided."""
