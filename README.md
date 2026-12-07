# TransitWatch AI

[![Backend tests](https://github.com/Joannaaddo8/TransitWatch-AI/actions/workflows/backend-tests.yml/badge.svg)](https://github.com/Joannaaddo8/TransitWatch-AI/actions/workflows/backend-tests.yml)

A transit reliability analytics API and dashboard built with FastAPI and React for the Transit Data Challenge 2026. It reads public GTFS schedule data, scores routes by reliability, finds peak delay hours, and turns the numbers into plain-language operational insights.

## Features

- **GTFS Static integration:** loads routes, trips, stop times and route shapes
- **Live vehicle positions:** reads the TTC GTFS Realtime feed (`/vehicles/live`)
- **Route reliability ranking:** on-time percentage and average delay per route
- **Delay trends by hour:** finds the peak disruption period
- **Rule-based operational insights:** worst and best routes, plus a recommended action
- **Interactive dashboard:** KPIs, charts and a route map (React + Vite)
- **Automated tests:** pytest unit and API tests, run on every push with GitHub Actions

## About the data

- Schedules and route shapes come from public **GTFS Static** files.
- The GTFS Static files contain schedules, not real arrival times. **Delays are simulated** by a fixed rule (`calculate_simulated_delay` in `backend/app/services/data_processor.py`) that adds more delay at peak hours. Reliability numbers show how the pipeline works; they are not real TTC performance.
- To keep the API fast, analytics use the first 50,000 stop-time rows.
- A small synthetic dataset (`backend/app/data/synthetic/transit_trips.csv`) is also included. No personal data is used. See [DATA_SOURCES_STATEMENT.md](backend/DATA_SOURCES_STATEMENT.md).

## Tech stack

**Backend:** Python 3.11, FastAPI, pandas, GTFS Realtime bindings, pytest, Docker
**Frontend:** React, Vite, Axios
**CI:** GitHub Actions

## API endpoints

| Method | Path | What it returns |
|---|---|---|
| GET | `/health` | Health check |
| GET | `/dashboard` | System KPIs, delay by hour, route summary |
| GET | `/insights` | Rule-based operational insights |
| GET | `/summary` | Plain-language operational summary |
| GET | `/routes/worst` | The 5 least reliable routes |
| GET | `/routes/shapes` | Route map coordinates |
| GET | `/vehicles/live` | Live vehicle positions (TTC GTFS Realtime) |

Interactive docs: run the backend and open `http://localhost:8000/docs`.

## Running locally

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

The API runs on `http://localhost:8000`.

Or with Docker (served on port 8001):

```bash
cd backend
docker compose up --build
```

### Run the tests

```bash
cd backend
pip install -r requirements-dev.txt
pytest -v
```

The tests don't need the internet: the live vehicle feed is replaced with fake data.

### Frontend

```bash
cd frontend
npm install
npm run dev
```

The dashboard runs on `http://localhost:5173`.

## Project structure

```text
backend/
  app/
    api/         FastAPI routes (one file per feature)
    services/    analytics, insights, ranking and data loading logic
    data/        GTFS static files and a synthetic sample
  tests/         pytest unit and API tests
frontend/
  src/           React pages and components
.github/workflows/backend-tests.yml   CI: runs the tests on every push
```

## Roadmap

- LLM-generated summaries (CrewAI + Mistral) alongside the rule-based summary
- Pydantic response models for every endpoint
- Real arrival data from GTFS Realtime trip updates instead of simulated delays
- A smaller data sample plus a download script, instead of committing full GTFS files

## Author

Joanna Addo · [LinkedIn](https://www.linkedin.com/in/joanna-addo)
