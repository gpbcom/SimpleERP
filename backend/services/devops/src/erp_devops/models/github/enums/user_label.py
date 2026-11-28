from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class UserLabel(StrEnum):
    """Every label the intake App puts on a user issue (D433).

    Attributes:
        USER: The family label of every issue that comes from a customer.
        USER_FEATURE_REQUEST: The component label of a feature request.
        USER_REPORTED_BUG: The component label of a bug report.
        NEEDS_MAINTAINER_APPROVAL: The label that keeps the issue in Backlog until a maintainer removes it.
    """

    USER = "USER"
    USER_FEATURE_REQUEST = "USER-FEATURE-REQUEST"
    USER_REPORTED_BUG = "USER-REPORTED-BUG"
    NEEDS_MAINTAINER_APPROVAL = "needs-maintainer-approval"
