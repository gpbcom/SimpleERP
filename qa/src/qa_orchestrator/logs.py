from __future__ import annotations

import logging
import sys

import structlog
from structlog.typing import FilteringBoundLogger


class LogSetup:
    """The fleet's structured JSON logs (CLAUDE.md §4): every line carries ``run_id`` and ``step``.

    Attributes:
        configured (bool): Whether structlog was configured in this process.
    """

    configured = False

    @classmethod
    def configure(cls, level: int = logging.INFO) -> None:
        """Configure structlog to write one JSON object per line to stderr, once per process.

        Args:
            level (int): The lowest level written.
        """
        if cls.configured:
            return
        structlog.configure(
            processors=[
                structlog.contextvars.merge_contextvars,
                structlog.processors.add_log_level,
                structlog.processors.TimeStamper(fmt="iso", utc=True),
                structlog.processors.JSONRenderer(),
            ],
            wrapper_class=structlog.make_filtering_bound_logger(level),
            logger_factory=structlog.PrintLoggerFactory(file=sys.stderr),
            cache_logger_on_first_use=False,
        )
        cls.configured = True


def get_logger(run_id: str, step: str) -> FilteringBoundLogger:
    """Return a logger whose every line carries the run and the step.

    Args:
        run_id (str): The run.
        step (str): The step.

    Returns:
        FilteringBoundLogger: The bound logger.
    """
    LogSetup.configure()
    logger: FilteringBoundLogger = structlog.get_logger().bind(run_id=run_id, step=step)
    return logger
