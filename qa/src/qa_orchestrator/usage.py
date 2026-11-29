from __future__ import annotations

from typing import ClassVar, Dict, Mapping, Optional, Set, Tuple

from claude_agent_sdk import AssistantMessage, Message, ResultMessage, ToolUseBlock
from pydantic import BaseModel, ConfigDict, Field


class TokenCounts(BaseModel):
    """The tokens of one model, by type, as the SimpleERP harness's PROGRESS.md counts them (§7.5, §11.5).

    Attributes:
        input (int): Input tokens not read from the cache.
        output (int): Output tokens.
        cache_write (int): Input tokens written to the prompt cache.
        cache_read (int): Input tokens read from the prompt cache.
    """

    model_config = ConfigDict(extra="forbid")

    input: int = Field(default=0, ge=0)
    output: int = Field(default=0, ge=0)
    cache_write: int = Field(default=0, ge=0)
    cache_read: int = Field(default=0, ge=0)

    @property
    def billable(self) -> int:
        """The tokens the token ceiling counts: input, output and cache writes, cache reads left out."""
        return self.input + self.output + self.cache_write

    def plus(self, other: TokenCounts) -> TokenCounts:
        """Return the sum of two counts.

        Args:
            other (TokenCounts): The counts to add.

        Returns:
            TokenCounts: A new count.
        """
        return TokenCounts(
            input=self.input + other.input,
            output=self.output + other.output,
            cache_write=self.cache_write + other.cache_write,
            cache_read=self.cache_read + other.cache_read,
        )


class UsageRecorder:
    """Count the tokens by model and type, the turns and the tool calls of one agent call, message by message.

    Attributes:
        API_KEYS (Tuple[str, str, str, str]): The keys of an API ``usage`` object, in the order of ``TokenCounts``.
        RESULT_KEYS (Tuple[str, str, str, str]): The keys of a result's ``modelUsage`` entry, in the same order.
        streamed (Dict[str, TokenCounts]): The tokens of the assistant messages seen, by model.
        reported (Optional[Dict[str, TokenCounts]]): The tokens the final result reports, by model.
        seen (Set[str]): The API message IDs already counted.
        turns (int): The assistant turns seen.
        tool_calls (Dict[str, int]): The tool calls, by tool name.
        result (Optional[ResultMessage]): The final result, once it arrives.

    Notes:
        - **Each API call counts once** (TKT-10): Claude Code sends one assistant message per content block of a
          response, each with the response's whole usage, so a message ID already counted is skipped.
        - The result's ``modelUsage`` is the authoritative count once it arrives; the streamed counts serve the token
          ceiling while the call runs, and a call stopped before its result.
    """

    API_KEYS: ClassVar[Tuple[str, str, str, str]] = (
        "input_tokens",
        "output_tokens",
        "cache_creation_input_tokens",
        "cache_read_input_tokens",
    )
    RESULT_KEYS: ClassVar[Tuple[str, str, str, str]] = (
        "inputTokens",
        "outputTokens",
        "cacheCreationInputTokens",
        "cacheReadInputTokens",
    )

    def __init__(self) -> None:
        """Create an empty recorder."""
        self.streamed: Dict[str, TokenCounts] = {}
        self.reported: Optional[Dict[str, TokenCounts]] = None
        self.seen: Set[str] = set()
        self.turns = 0
        self.tool_calls: Dict[str, int] = {}
        self.result: Optional[ResultMessage] = None

    def _counts(self, usage: Mapping[str, object], keys: Tuple[str, str, str, str]) -> TokenCounts:
        """Read the four counts of a usage mapping, a missing or non-integer value counting as zero."""
        values = [usage.get(key, 0) for key in keys]
        numbers = [value if isinstance(value, int) and not isinstance(value, bool) else 0 for value in values]
        return TokenCounts(input=numbers[0], output=numbers[1], cache_write=numbers[2], cache_read=numbers[3])

    def record(self, message: Message) -> None:
        """Count one message of the SDK stream.

        Args:
            message (Message): Any message the SDK yields; only assistant and result messages count.
        """
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if isinstance(block, ToolUseBlock):
                    self.tool_calls[block.name] = self.tool_calls.get(block.name, 0) + 1
            key = message.message_id if message.message_id else f"anonymous-{self.turns}"
            if key in self.seen:
                return
            self.seen.add(key)
            self.turns += 1
            if message.usage:
                counts = self._counts(message.usage, self.API_KEYS)
                self.streamed[message.model] = self.streamed.get(message.model, TokenCounts()).plus(counts)
        elif isinstance(message, ResultMessage):
            self.result = message
            if message.model_usage:
                self.reported = {
                    model: self._counts(usage, self.RESULT_KEYS)
                    for model, usage in message.model_usage.items()
                    if isinstance(usage, Mapping)
                }

    def by_model(self) -> Dict[str, TokenCounts]:
        """Return the tokens by model: the result's report when it came, else the streamed counts."""
        return dict(self.reported) if self.reported is not None else dict(self.streamed)

    def billable(self) -> int:
        """Return the tokens the ceiling counts so far, over every model."""
        return sum(counts.billable for counts in self.by_model().values())
