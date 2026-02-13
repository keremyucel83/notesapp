"""RSS/Atom feed ingestion connector.

This is the simplest connector to implement and test — no API keys required.
Useful for ingesting news feeds as a starting point for the MVP.
"""

import logging
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

import feedparser  # type: ignore[import]

from sources.base import BaseSource, RawPost

logger = logging.getLogger(__name__)


class RSSSource(BaseSource):
    def __init__(self, feed_urls: list[str]) -> None:
        self._feed_urls = feed_urls

    @property
    def source_name(self) -> str:
        return "rss"

    async def connect(self) -> None:
        logger.info("RSS source initialized with %d feeds", len(self._feed_urls))

    async def stream(self) -> list[RawPost]:
        posts: list[RawPost] = []

        for url in self._feed_urls:
            try:
                feed = feedparser.parse(url)
                for entry in feed.entries:
                    created_at = self._parse_date(entry.get("published", ""))
                    posts.append(
                        RawPost(
                            text=entry.get("title", "") + " " + entry.get("summary", ""),
                            source=self.source_name,
                            author=entry.get("author", "unknown"),
                            url=entry.get("link", url),
                            created_at=created_at,
                            metadata={"feed_url": url},
                        )
                    )
            except Exception:
                logger.exception("Failed to parse feed: %s", url)

        return posts

    async def disconnect(self) -> None:
        pass

    @staticmethod
    def _parse_date(date_str: str) -> datetime:
        if not date_str:
            return datetime.now(timezone.utc)
        try:
            return parsedate_to_datetime(date_str).astimezone(timezone.utc)
        except (ValueError, TypeError):
            return datetime.now(timezone.utc)
