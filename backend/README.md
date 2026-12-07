# TransitWatch AI — Backend

TransitWatch AI is a smart transit reliability backend that processes transit trip data, generates performance KPIs, detects delay patterns, and produces rule-based operational insights.

## Features

- Synthetic transit data ingestion
- Delay detection
- KPI generation
- Route reliability scoring
- Time-based delay trends
- Rule-based operational insights
- Recommended operational actions
- FastAPI API endpoints
- Dockerized backend environment

## Data Source

The API analyzes public GTFS Static schedule data in `app/data/gtfs_static/`.
Delays are simulated by a fixed rule, because schedule files have no real arrival times.
A small synthetic sample is also in `app/data/synthetic/transit_trips.csv`.

No personally identifiable information (PII) is used.

## Run Backend with Docker

```bash
cd backend
docker compose up --build
```

The API is then on `http://localhost:8001` (docs at `/docs`).

## Run the tests

```bash
cd backend
pip install -r requirements-dev.txt
pytest -v
```
