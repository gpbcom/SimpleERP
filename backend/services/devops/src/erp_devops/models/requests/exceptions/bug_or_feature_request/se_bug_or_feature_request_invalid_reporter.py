from __future__ import annotations

from erp_devops.models.requests.exceptions.bug_or_feature_request.se_invalid_bug_or_feature_request_exception import (
    SEInvalidBugOrFeatureRequestException,
)


class SEBugOrFeatureRequestInvalidReporter(SEInvalidBugOrFeatureRequestException):
    """Exception raised when an invalid ``reporter`` is provided."""
