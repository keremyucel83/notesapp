"""Abstract base class for all data source connectors."""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass
class RawPost:
    """Normalized representation of a social media post or news item."""

    text: str
    source: str  # "twitter", "reddit", "rss", etc.
    author: str
    url: str
    created_at: datetime
    metadata: dict[str, str] = field(default_factory=dict)
    ingested_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def to_kafka_value(self) -> dict[str, str | dict[str, str]]:
        return {
            "text": self.text,
            "source": self.source,
            "author": self.author,
            "url": self.url,
            "created_at": self.created_at.isoformat(),
            "ingested_at": self.ingested_at.isoformat(),
            "metadata": self.metadata,
        }


class BaseSource(ABC):
    """Interface that all data source connectors must implement."""

    @property
    @abstractmethod
    def source_name(self) -> str:
        """Unique identifier for this source (e.g., 'twitter', 'reddit')."""
        ...

    @abstractmethod
    async def connect(self) -> None:
        """Initialize connections, authenticate, etc."""
        ...

    @abstractmethod
    async def stream(self) -> list[RawPost]:
        """Fetch the next batch of posts from this source."""
        ...

    @abstractmethod
    async def disconnect(self) -> None:
        """Clean up resources."""
        ...
