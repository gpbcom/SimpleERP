from __future__ import annotations


class SEInvalidRequestNoticeException(Exception):
    """Exception raised when an invalid RequestNotice is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERequestNoticeInvalidAiDisclosed(SEInvalidRequestNoticeException):
    """Exception raised when an invalid ``ai_disclosed`` is provided."""


class SERequestNoticeInvalidChannel(SEInvalidRequestNoticeException):
    """Exception raised when an invalid ``channel`` is provided."""


class SERequestNoticeInvalidCompany(SEInvalidRequestNoticeException):
    """Exception raised when an invalid ``company`` is provided."""


class SERequestNoticeInvalidCreatedAt(SEInvalidRequestNoticeException):
    """Exception raised when an invalid ``created_at`` is provided."""


class SERequestNoticeInvalidFactoryLink(SEInvalidRequestNoticeException):
    """Exception raised when an invalid ``factory_link`` is provided."""


class SERequestNoticeInvalidKind(SEInvalidRequestNoticeException):
    """Exception raised when an invalid ``kind`` is provided."""


class SERequestNoticeInvalidReason(SEInvalidRequestNoticeException):
    """Exception raised when an invalid ``reason`` is provided."""


class SERequestNoticeInvalidRelease(SEInvalidRequestNoticeException):
    """Exception raised when an invalid ``release`` is provided."""


class SERequestNoticeInvalidReporter(SEInvalidRequestNoticeException):
    """Exception raised when an invalid ``reporter`` is provided."""


class SERequestNoticeInvalidRequest(SEInvalidRequestNoticeException):
    """Exception raised when an invalid ``request`` is provided."""


class SERequestNoticeInvalidStatus(SEInvalidRequestNoticeException):
    """Exception raised when an invalid ``status`` is provided."""


class SERequestNoticeInvalidText(SEInvalidRequestNoticeException):
    """Exception raised when an invalid ``text`` is provided."""
