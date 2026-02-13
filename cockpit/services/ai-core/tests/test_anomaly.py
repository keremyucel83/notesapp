from core.anomaly import SentimentAnomalyDetector


def test_no_alert_during_warmup() -> None:
    """Detector should not alert until it has enough baseline data."""
    detector = SentimentAnomalyDetector(window_size=100)
    for _ in range(5):
        alert = detector.ingest(0.5)
    assert alert is None


def test_no_alert_on_normal_data() -> None:
    """Stable sentiment should not trigger alerts."""
    detector = SentimentAnomalyDetector(window_size=50, spike_factor=2.5)
    for _ in range(50):
        alert = detector.ingest(0.3)
    assert alert is None


def test_alert_on_negative_spike() -> None:
    """A sudden drop in sentiment should trigger an alert."""
    detector = SentimentAnomalyDetector(window_size=50, spike_factor=2.0)

    # Build up a stable positive baseline
    for _ in range(50):
        detector.ingest(0.5)

    # Inject a sharp negative spike
    alert = detector.ingest(-1.0)
    assert alert is not None
    assert alert.severity in ("low", "medium", "high", "critical")
    assert alert.current_score == -1.0
