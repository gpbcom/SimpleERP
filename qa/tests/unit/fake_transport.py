from __future__ import annotations

import json
from collections.abc import AsyncIterator, Callable, Sequence
from typing import Dict, List, Optional

import anyio
from anyio.streams.memory import MemoryObjectReceiveStream, MemoryObjectSendStream
from claude_agent_sdk import Transport
from pydantic import JsonValue

Script = Callable[[str], Sequence[Dict[str, JsonValue]]]


class FakeTransport(Transport):
    """A Claude Code CLI stand-in for the Agent SDK: it answers the control protocol and plays a script.

    The SDK writes its ``initialize`` control request, then the user prompt; the fake answers the first with a
    success and the second with the messages the script returns for that prompt, then ends the stream, as the CLI
    does at the end of a one-shot query. With ``hang`` it never answers the prompt, to test the timeout.
    """

    def __init__(self, script: Script, hang: bool = False) -> None:
        self.script = script
        self.hang = hang
        self.prompts: List[str] = []
        self.control_requests: List[str] = []
        self.sender: Optional[MemoryObjectSendStream[Dict[str, JsonValue]]] = None
        self.receiver: Optional[MemoryObjectReceiveStream[Dict[str, JsonValue]]] = None
        self.ready = False
        self.closed = False

    async def connect(self) -> None:
        self.sender, self.receiver = anyio.create_memory_object_stream[Dict[str, JsonValue]](max_buffer_size=1000)
        self.ready = True

    async def write(self, data: str) -> None:
        assert self.sender is not None
        message = json.loads(data)
        if message.get("type") == "control_request":
            self.control_requests.append(str(message["request"].get("subtype")))
            response = {"subtype": "success", "request_id": message["request_id"], "response": {}}
            await self.sender.send({"type": "control_response", "response": response})
            return
        if message.get("type") == "user":
            prompt = str(message["message"]["content"])
            self.prompts.append(prompt)
            if self.hang:
                return
            for reply in self.script(prompt):
                await self.sender.send(reply)
            await self.sender.aclose()

    async def read_messages(self) -> AsyncIterator[Dict[str, JsonValue]]:
        assert self.receiver is not None
        async for message in self.receiver:
            yield message

    async def close(self) -> None:
        self.closed = True
        self.ready = False
        if self.sender is not None:
            await self.sender.aclose()
        if self.receiver is not None:
            await self.receiver.aclose()

    def is_ready(self) -> bool:
        return self.ready

    async def end_input(self) -> None:
        return None


def usage(input_tokens: int, output_tokens: int, cache_write: int = 0, cache_read: int = 0) -> Dict[str, JsonValue]:
    return {
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "cache_creation_input_tokens": cache_write,
        "cache_read_input_tokens": cache_read,
    }


def assistant(
    model: str,
    message_id: str,
    text: str = "Working.",
    tokens: Optional[Dict[str, JsonValue]] = None,
    tool: Optional[str] = None,
) -> Dict[str, JsonValue]:
    content: List[JsonValue] = [{"type": "text", "text": text}]
    if tool:
        content.append({"type": "tool_use", "id": f"tool-{message_id}", "name": tool, "input": {}})
    return {
        "type": "assistant",
        "message": {"id": message_id, "model": model, "content": content, "usage": tokens if tokens else usage(0, 0)},
        "parent_tool_use_id": None,
        "session_id": "session-1",
    }


def result(
    num_turns: int,
    model_usage: Optional[Dict[str, JsonValue]] = None,
    subtype: str = "success",
    is_error: bool = False,
    cost_usd: float = 0.01,
) -> Dict[str, JsonValue]:
    message: Dict[str, JsonValue] = {
        "type": "result",
        "subtype": subtype,
        "duration_ms": 1200,
        "duration_api_ms": 900,
        "is_error": is_error,
        "num_turns": num_turns,
        "session_id": "session-1",
        "total_cost_usd": cost_usd,
        "result": "Done.",
    }
    if model_usage is not None:
        message["modelUsage"] = model_usage
    return message


def model_usage(input_tokens: int, output_tokens: int, cache_write: int = 0, cache_read: int = 0) -> JsonValue:
    return {
        "inputTokens": input_tokens,
        "outputTokens": output_tokens,
        "cacheCreationInputTokens": cache_write,
        "cacheReadInputTokens": cache_read,
        "costUSD": 0.01,
    }
