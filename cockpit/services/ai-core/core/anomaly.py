"""Anomaly detection for crisis identification.

Uses a rolling-window approach to detect sentiment spikes that deviate
significantly from the recent baseline. When negative sentiment volume
exceeds a configurable threshold above the rolling mean, a crisis alert
is triggered.
"""

from collections import deque
from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass
class AnomalyAlert:
    timestamp: datetime
    current_score: float
    baseline_score: float
    deviation: float
    severity: str  # "low", "medium", "high", "critical"
    message: str


class SentimentAnomalyDetector:
    def __init__(
        self,
        window_size: int = 100,
        spike_factor: float = 2.5,
    ) -> None:
        self._window_size = window_size
        self._spike_factor = spike_factor
        self._scores: deque[float] = deque(maxlen=window_size)

    @property
    def baseline(self) -> float | None:
        if len(self._scores) < 10:
            return None
        return sum(self._scores) / len(self._scores)

    @property
    def std_dev(self) -> float | None:
        baseline = self.baseline
        if baseline is None:
            return None
        variance = sum((s - baseline) ** 2 for s in self._scores) / len(self._scores)
        return variance**0.5

    def ingest(self, sentiment_value: float) -> AnomalyAlert | None:
        """Ingest a new sentiment score and check for anomalies.

        Returns an AnomalyAlert if the score represents a significant
        negative deviation from baseline; None otherwise.
        """
        baseline = self.baseline
        std = self.std_dev

        self._scores.append(sentiment_value)

        if baseline is None or std is None:
            return None

        # Only alert on negative deviations (crisis = sentiment dropping)
        deviation = (baseline - sentiment_value) / std if std > 0 else 0.0

        if deviation < self._spike_factor:
            return None

        severity = self._classify_severity(deviation)

        return AnomalyAlert(
            timestamp=datetime.now(timezone.utc),
            current_score=sentiment_value,
            baseline_score=baseline,
            deviation=deviation,
            severity=severity,
            message=(
                f"Sentiment anomaly detected: current={sentiment_value:.2f}, "
                f"baseline={baseline:.2f}, deviation={deviation:.1f}σ"
            ),
        )

    def _classify_severity(self, deviation: float) -> str:
        if deviation >= 5.0:
            return "critical"
        if deviation >= 4.0:
            return "high"
        if deviation >= 3.0:
            return "medium"
        return "low"
