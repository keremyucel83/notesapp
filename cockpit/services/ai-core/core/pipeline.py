"""Main processing pipeline.

Orchestrates sentiment analysis and anomaly detection. Designed to be
called from a Kafka consumer that reads raw social media posts.
"""

from dataclasses import dataclass
from datetime import datetime, timezone

from core.anomaly import AnomalyAlert, SentimentAnomalyDetector
from core.sentiment import SentimentAnalyzer, SentimentResult


@dataclass
class ProcessedPost:
    original_text: str
    source: str
    sentiment: SentimentResult
    alert: AnomalyAlert | None
    processed_at: datetime


class CockpitPipeline:
    def __init__(self) -> None:
        self._sentiment = SentimentAnalyzer()
        self._anomaly = SentimentAnomalyDetector()
        self._initialized = False

    def initialize(self) -> None:
        """Load ML models. Call once at startup."""
        self._sentiment.load()
        self._initialized = True

    def process(self, text: str, source: str = "unknown") -> ProcessedPost:
        """Process a single social media post through the full pipeline."""
        if not self._initialized:
            raise RuntimeError("Pipeline not initialized. Call initialize() first.")

        sentiment = self._sentiment.analyze(text)
        alert = self._anomaly.ingest(sentiment.sentiment_value)

        return ProcessedPost(
            original_text=text,
            source=source,
            sentiment=sentiment,
            alert=alert,
            processed_at=datetime.now(timezone.utc),
        )
