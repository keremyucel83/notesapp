"""Twitter/X data source connector.

Placeholder for the X API v2 integration. Requires API keys to be
configured via environment variables.
"""

import logging

from sources.base import BaseSource, RawPost

logger = logging.getLogger(__name__)


class TwitterSource(BaseSource):
    def __init__(self, bearer_token: str, search_queries: list[str]) -> None:
        self._bearer_token = bearer_token
        self._search_queries = search_queries

    @property
    def source_name(self) -> str:
        return "twitter"

    async def connect(self) -> None:
        # TODO: Validate bearer token with X API v2
        logger.info("Twitter source configured with %d queries", len(self._search_queries))

    async def stream(self) -> list[RawPost]:
        # TODO: Implement X API v2 filtered stream or recent search
        logger.warning("Twitter source not yet implemented — returning empty batch")
        return []

    async def disconnect(self) -> None:
        pass
