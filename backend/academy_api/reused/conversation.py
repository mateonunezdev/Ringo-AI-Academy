"""Conversation domain model adapted from the owner-authored Ringo codebase.

Source: services/ringo-core/ringo_core/conversation/manager.py
Snapshot: 76090800dd74a3f131f079374305b3141a2234b1
Author: Mateo Daniel Núñez
AI assistance: removed private absolute paths and JSON-file persistence; the
Academy stores the serialized model through its parameterized SQLite settings
repository while preserving message, status, summary, topic, and history logic.
"""

from dataclasses import dataclass, field, fields
from datetime import UTC, datetime
from enum import Enum
from typing import Any
from uuid import uuid4


class ConversationStatus(Enum):
    ACTIVE = "active"
    ARCHIVED = "archived"
    CLOSED = "closed"


@dataclass
class Conversation:
    id: str = field(default_factory=lambda: str(uuid4())[:8])
    title: str = "Ringo AI Tutor"
    status: ConversationStatus = ConversationStatus.ACTIVE
    created_at: str = field(default_factory=lambda: datetime.now(UTC).isoformat())
    updated_at: str = field(default_factory=lambda: datetime.now(UTC).isoformat())
    messages: list[dict[str, Any]] = field(default_factory=list)
    summary: str = ""
    topics: list[str] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)

    def add_message(
        self, role: str, content: str, metadata: dict[str, Any] | None = None
    ) -> None:
        self.messages.append(
            {
                "role": role,
                "content": content,
                "timestamp": datetime.now(UTC).isoformat(),
                "metadata": metadata or {},
            }
        )
        self.updated_at = datetime.now(UTC).isoformat()

    def get_recent_messages(self, count: int = 20) -> list[dict[str, Any]]:
        return self.messages[-count:]

    def to_dict(self) -> dict[str, Any]:
        data = {field_.name: getattr(self, field_.name) for field_ in fields(self)}
        data["status"] = self.status.value
        return data

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Conversation":
        valid_fields = {field_.name for field_ in fields(cls)}
        filtered = {key: value for key, value in data.items() if key in valid_fields}
        filtered["status"] = ConversationStatus(filtered.get("status", "active"))
        return cls(**filtered)
