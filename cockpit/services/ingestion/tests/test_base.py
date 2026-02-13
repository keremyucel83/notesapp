from datetime import datetime, timezone

from sources.base import RawPost


def test_raw_post_to_kafka_value() -> None:
    post = RawPost(
        text="Test post content",
        source="test",
        author="tester",
        url="https://example.com/1",
        created_at=datetime(2025, 1, 1, tzinfo=timezone.utc),
    )
    value = post.to_kafka_value()
    assert value["text"] == "Test post content"
    assert value["source"] == "test"
    assert value["author"] == "tester"
    assert "ingested_at" in value
