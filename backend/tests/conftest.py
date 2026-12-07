import os
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

BACKEND_DIR = Path(__file__).resolve().parents[1]

# Some loaders read files with paths relative to backend/,
# so the tests always run from that folder.
os.chdir(BACKEND_DIR)

from app.main import app  # noqa: E402


@pytest.fixture(scope="session")
def client():
    return TestClient(app)


@pytest.fixture
def sample_analysis():
    """A small, hand-made analytics result so tests know the exact answers."""
    return {
        "total_trips": 10,
        "delayed_trips": 4,
        "on_time_trips": 6,
        "delay_by_hour": {"7 AM": 5, "8 AM": 12, "9 AM": 3},
        "route_summary": {
            "1": {"total_trips": 4, "delayed_trips": 0, "total_delay_minutes": 0,
                  "reliability_score": 100.0, "average_delay_minutes": 0.0},
            "2": {"total_trips": 3, "delayed_trips": 2, "total_delay_minutes": 8,
                  "reliability_score": 33.33, "average_delay_minutes": 2.67},
            "3": {"total_trips": 3, "delayed_trips": 2, "total_delay_minutes": 12,
                  "reliability_score": 33.34, "average_delay_minutes": 4.0},
        },
        "raw_trips": [],
    }
