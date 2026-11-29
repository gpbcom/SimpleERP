from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class UserFeatureLabel(StrEnum):
    """The label that marks an issue as a user's own, in the family of a user feature.

    Attributes:
        USER: The label ``USER``, which D433 puts on every issue a customer wrote.
    """

    USER = "USER"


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


@unique
class UserTicketLabel(StrEnum):
    """The component label of a user ticket, which says what kind of request it gathers.

    Attributes:
        USER_FEATURE_REQUEST: A customer asks for a feature.
        USER_REPORTED_BUG: A customer reports a bug.
    """

    USER_FEATURE_REQUEST = "USER-FEATURE-REQUEST"
    USER_REPORTED_BUG = "USER-REPORTED-BUG"
