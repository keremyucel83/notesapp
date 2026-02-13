"""Kafka consumer that reads raw posts and runs them through the AI pipeline.

This is the main entry point for the AI core service.
"""

import asyncio
import json
import logging

from aiokafka import AIOKafkaConsumer  # type: ignore[import]

from core.pipeline import CockpitPipeline

logger = logging.getLogger(__name__)

TOPIC = "cockpit.raw-posts"
BOOTSTRAP_SERVERS = "localhost:9092"
GROUP_ID = "cockpit-ai-core"


async def run_consumer() -> None:
    pipeline = CockpitPipeline()
    pipeline.initialize()
    logger.info("AI pipeline initialized, starting Kafka consumer...")

    consumer = AIOKafkaConsumer(
        TOPIC,
        bootstrap_servers=BOOTSTRAP_SERVERS,
        group_id=GROUP_ID,
        value_deserializer=lambda v: json.loads(v.decode("utf-8")),
    )

    await consumer.start()
    logger.info("Consumer started, listening on topic: %s", TOPIC)

    try:
        async for message in consumer:
            try:
                data = message.value
                text = data.get("text", "")
                source = data.get("source", "unknown")

                result = pipeline.process(text, source)

                if result.alert:
                    logger.warning(
                        "CRISIS ALERT [%s]: %s",
                        result.alert.severity.upper(),
                        result.alert.message,
                    )
                    # TODO: Publish alert to cockpit.alerts topic

                logger.debug(
                    "Processed: source=%s sentiment=%s score=%.2f",
                    source,
                    result.sentiment.label,
                    result.sentiment.score,
                )
            except Exception:
                logger.exception("Failed to process message at offset %d", message.offset)
    finally:
        await consumer.stop()


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(run_consumer())
