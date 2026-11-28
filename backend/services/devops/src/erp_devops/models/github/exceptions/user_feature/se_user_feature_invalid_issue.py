from __future__ import annotations

# First-party imports
from erp_devops.models.github.exceptions.user_feature.se_invalid_user_feature_exception import (
    SEInvalidUserFeatureException,
)


class SEUserFeatureInvalidIssue(SEInvalidUserFeatureException):
    """Exception raised when an invalid ``issue`` is provided."""
