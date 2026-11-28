from __future__ import annotations

# Standard library imports
import asyncio
from logging import Logger, getLogger
from typing import Awaitable, Callable, ClassVar, Optional, Tuple, Type


class CallRetrier:
    """Call an asynchronous operation again when it fails for a reason that may pass.

    Attributes:
        RETRIES (int): How many times a failed call is retried, after the first call.
        base_wait_ms (int): The wait before the first retry, in milliseconds. Each retry waits twice the previous one.
        logger (Logger): Logger instance.

    Notes:
        - The waits are base, 2 times base then 4 times base, as BR-F3-32 asks (1, 2 and 4 s).
        - **A refusal is never retried**: an exception outside ``retryable`` propagates at once, because asking again
          cannot change the answer and would only delay the person's error.
        - The class is generic: the caller names the exceptions that mean "not answering", so it imports no storage.
    """

    RETRIES: ClassVar[int] = 3

    def __init__(self, base_wait_ms: int, logger: Optional[Logger] = None) -> None:
        """Keep the first wait and the logger.

        Args:
            base_wait_ms (int): The wait before the first retry, in milliseconds.
            logger (Optional[Logger]): Logger instance.
        """
        self.base_wait_ms = base_wait_ms
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    async def call[T](
        self,
        operation: Callable[[], Awaitable[T]],
        retryable: Tuple[Type[Exception], ...],
    ) -> T:
        """Call ``operation``, retrying it when it raises a retryable error.

        Args:
            operation (Callable[[], Awaitable[T]]): The call to make, with no argument.
            retryable (Tuple[Type[Exception], ...]): The exceptions that justify a retry.

        Returns:
            T: What ``operation`` returned.

        Raises:
            Exception: The last retryable error once every retry failed, or any other error at once.
        """
        attempt = 0
        while True:
            try:
                return await operation()
            except retryable as error:
                if attempt >= self.RETRIES:
                    self.logger.error("Giving up after %d retries: %s.", self.RETRIES, type(error).__name__)
                    raise
                wait_ms = self.base_wait_ms * 2**attempt
                attempt += 1
                self.logger.warning("Retry %d of %d in %d ms.", attempt, self.RETRIES, wait_ms)
                await asyncio.sleep(wait_ms / 1000)
