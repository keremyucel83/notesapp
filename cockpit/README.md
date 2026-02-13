# Cockpit

AI-powered real-time social media crisis management platform.

Cockpit proactively detects potential PR crises by analyzing social media data streams
and alerting management teams before issues escalate.

## Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Data Sources   │───▶│    AI Core       │───▶│   Application   │
│                 │    │                 │    │                 │
│ • Twitter/X     │    │ • Sentiment NLP │    │ • Dashboard     │
│ • Reddit        │    │ • Anomaly Det.  │    │ • Alerts        │
│ • RSS Feeds     │    │ • Crisis Scoring│    │ • Notifications │
└─────────────────┘    └─────────────────┘    └─────────────────┘
        │                      │                      │
        └──────────┬───────────┘                      │
                   ▼                                  │
            ┌─────────────┐                           │
            │    Kafka     │◀──────────────────────────┘
            └─────────────┘
```

## Tech Stack

| Component       | Technology                                    |
|-----------------|-----------------------------------------------|
| Backend API     | FastAPI (Python 3.12)                         |
| AI / NLP        | HuggingFace Transformers, spaCy, scikit-learn |
| Frontend        | React 18, TypeScript, Vite                    |
| Message Broker  | Apache Kafka                                  |
| Database        | PostgreSQL 16 + TimescaleDB                   |
| Cache           | Redis 7                                       |
| Task Queue      | Celery                                        |

## Quick Start

```bash
# Start all infrastructure and services
docker compose up -d

# Backend only (development)
cd services/backend
pip install -e ".[dev]"
uvicorn app.main:app --reload

# Frontend only (development)
cd frontend
npm install
npm run dev
```

## Project Structure

```
cockpit/
├── services/
│   ├── backend/       # FastAPI REST + WebSocket API
│   ├── ai-core/       # ML pipeline (sentiment, anomaly detection)
│   └── ingestion/     # Data source connectors (Twitter, Reddit, RSS)
├── frontend/          # React dashboard
├── infra/             # Infrastructure configs
└── docker-compose.yml
```

## Development

Run tests for each service:

```bash
# Backend
cd services/backend && pytest -v

# AI Core
cd services/ai-core && pytest -v

# Ingestion
cd services/ingestion && pytest -v
```
