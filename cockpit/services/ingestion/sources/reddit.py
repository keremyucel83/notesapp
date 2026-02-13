"""Reddit data source connector.

Placeholder for Reddit API integration. Uses the public JSON endpoints
or authenticated API for higher rate limits.
"""

import logging

from sources.base import BaseSource, RawPost

logger = logging.getLogger(__name__)


class RedditSource(BaseSource):
    def __init__(self, subreddits: list[str]) -> None:
        self._subreddits = subreddits

    @property
    def source_name(self) -> str:
        return "reddit"

    async def connect(self) -> None:
        logger.info("Reddit source configured for subreddits: %s", self._subreddits)

    async def stream(self) -> list[RawPost]:
        # TODO: Implement Reddit API polling (r/subreddit/new.json)
        logger.warning("Reddit source not yet implemented — returning empty batch")
        return []

    async def disconnect(self) -> None:
        pass
