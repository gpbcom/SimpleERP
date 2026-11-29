from __future__ import annotations

# First-party imports
from erp_devops.models.reads.exceptions.user_feature_item.se_invalid_user_feature_item_exception import (
    SEInvalidUserFeatureItemException,
)


class SEUserFeatureItemInvalidState(SEInvalidUserFeatureItemException):
    """Exception raised when an invalid ``state`` is provided."""
