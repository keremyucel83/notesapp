from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Cockpit API"
    debug: bool = False

    # Database
    database_url: str = "postgresql+asyncpg://cockpit:cockpit@localhost:5432/cockpit"

    # Redis
    redis_url: str = "redis://localhost:6379/0"

    # Kafka
    kafka_bootstrap_servers: str = "localhost:9092"
    kafka_consumer_group: str = "cockpit-backend"

    # CORS
    allowed_origins: list[str] = ["http://localhost:5173"]

    # Alerts
    alert_sentiment_threshold: float = -0.6
    alert_volume_spike_factor: float = 2.5

    model_config = {"env_prefix": "COCKPIT_"}


settings = Settings()
