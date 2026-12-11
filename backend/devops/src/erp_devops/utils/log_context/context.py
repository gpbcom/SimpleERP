from __future__ import annotations

# Standard library imports
from contextvars import ContextVar, Token
from typing import ClassVar, Optional

# First-party imports
from erp_models.context.log.tags import LogTags


class LogContext:
    """The tags of the request being answered, kept for the task that answers it.

    Attributes:
        UNSET (ClassVar[str]): The text written for a tag that is not bound.
        CURRENT (ClassVar[ContextVar[Optional[LogTags]]]): The tags bound for the current task, or ``None``.

    Notes:
        - **The tags live in a ``ContextVar``**, so two tasks that run at once never see each other's tags.
        - ``enter`` returns the token that ``leave`` gives back, so that a nested context restores the outer one.
    """

    UNSET: ClassVar[str] = "-"
    CURRENT: ClassVar[ContextVar[Optional[LogTags]]] = ContextVar("devops-log-context", default=None)

    ############################
    # Publicly Exposed Methods #
    ############################

    @classmethod
    def enter(cls, tags: LogTags) -> Token[Optional[LogTags]]:
        """Bind the tags of a request.

        Args:
            tags (LogTags): The company, the request, the feature and the endpoint, as far as they are known.

        Returns:
            Token[Optional[LogTags]]: The token that restores the previous tags.

        Notes:
            - Runs for every event: its outcome is logged by the request middleware that binds it.
        """
        return cls.CURRENT.set(tags)

    @classmethod
    def leave(cls, token: Token[Optional[LogTags]]) -> None:
        """Restore the tags that were bound before ``enter``.

        Args:
            token (Token[Optional[LogTags]]): The token ``enter`` returned.
        """
        cls.CURRENT.reset(token)

    @classmethod
    def tags(cls) -> LogTags:
        """Give the tags bound now.

        Returns:
            LogTags: The bound tags, or empty ones outside a request.

        Notes:
            - Runs for every event: it never logs, because the log filter calls it for each record.
        """
        return cls.CURRENT.get() or LogTags()
