"""Provider contracts adapted from the owner-authored Ringo codebase.

Source: services/ringo-core/ringo_core/agent/providers/base.py
Snapshot: 76090800dd74a3f131f079374305b3141a2234b1
Author: Mateo Daniel Núñez
AI assistance: imports were modernized and null-content normalization was
applied to Message as well as responses for defensive API compatibility.
"""

from abc import ABC, abstractmethod
from collections.abc import AsyncGenerator
from dataclasses import dataclass, field
from typing import Any

from pydantic import BaseModel, field_validator


@dataclass
class ProviderConfig:
    name: str
    api_key: str | None = field(default=None, repr=False)
    base_url: str | None = None
    model: str = ""
    extra_params: dict[str, Any] = field(default_factory=dict)


class Message(BaseModel):
    role: str
    content: str
    tool_calls: list[dict[str, Any]] | None = None
    tool_call_id: str | None = None

    @field_validator("content", mode="before")
    @classmethod
    def _null_content_is_empty(cls, value: object) -> object:
        return "" if value is None else value


class CompletionResponse(BaseModel):
    content: str
    tool_calls: list[dict[str, Any]] | None = None
    usage: dict[str, Any] | None = None
    model: str
    finish_reason: str | None = None
    metadata: dict[str, Any] | None = None

    @field_validator("content", mode="before")
    @classmethod
    def _null_content_is_empty(cls, value: object) -> object:
        return "" if value is None else value


class StreamChunk(BaseModel):
    content: str = ""
    tool_calls: list[dict[str, Any]] | None = None
    finish_reason: str | None = None
    is_done: bool = False
    metadata: dict[str, Any] | None = None

    @field_validator("content", mode="before")
    @classmethod
    def _null_content_is_empty(cls, value: object) -> object:
        return "" if value is None else value


class LLMProvider(ABC):
    def __init__(self, config: ProviderConfig):
        self.config = config

    @abstractmethod
    async def complete(
        self,
        messages: list[Message],
        tools: list[dict[str, Any]] | None = None,
        temperature: float = 0.7,
        max_tokens: int | None = None,
    ) -> CompletionResponse: ...

    async def stream_complete(
        self,
        messages: list[Message],
        tools: list[dict[str, Any]] | None = None,
        temperature: float = 0.7,
        max_tokens: int | None = None,
    ) -> AsyncGenerator[StreamChunk, None]:
        response = await self.complete(messages, tools, temperature, max_tokens)
        yield StreamChunk(
            content=response.content,
            tool_calls=response.tool_calls,
            finish_reason=response.finish_reason,
            is_done=True,
        )

    @abstractmethod
    async def list_models(self) -> list[str]: ...

    @property
    @abstractmethod
    def provider_name(self) -> str: ...
