"""Unit tests: each service function on its own, with known inputs."""
import pytest

from app.services import analytics_engine, data_processor
from app.services.data_processor import calculate_simulated_delay, format_hour
from app.services.insights_engine import (
    classify_reliability,
    format_delay_time,
    generate_insights,
)
from app.services.route_ranking_service import get_top_worst_routes
from app.services.summary_engine import generate_operational_summary


@pytest.mark.parametrize(
    "hour, expected",
    [(0, "12 AM"), (7, "7 AM"), (12, "12 PM"), (17, "5 PM"), (25, "1 AM")],
)
def test_format_hour(hour, expected):
    # GTFS allows hours past 24 (e.g. 25:10 for trips after midnight)
    assert format_hour(hour) == expected


def test_simulated_delay_is_higher_at_peak():
    assert calculate_simulated_delay("501", 8) > calculate_simulated_delay("501", 13)


def test_simulated_delay_routes_starting_with_3_are_on_time_off_peak():
    assert calculate_simulated_delay("300", 13) == 0


@pytest.mark.parametrize(
    "minutes, expected",
    [(45, "45 minutes"), (60, "1 hours 0 minutes"), (13804, "230 hours 4 minutes")],
)
def test_format_delay_time(minutes, expected):
    assert format_delay_time(minutes) == expected


@pytest.mark.parametrize(
    "score, expected",
    [(10, "Low reliability"), (50, "Moderate reliability"), (80, "Good reliability")],
)
def test_classify_reliability_boundaries(score, expected):
    assert classify_reliability(score) == expected


def test_worst_routes_sorted_lowest_reliability_first(sample_analysis):
    result = get_top_worst_routes(sample_analysis, limit=2)

    assert [r["route"] for r in result] == ["Route 2", "Route 3"]
    assert result[0]["reliability_score"] == 33.33


def test_insights_find_peak_hour_and_recommend_worst_route(sample_analysis):
    insights = generate_insights(sample_analysis)

    assert insights[0]["title"] == "Peak Disruption"
    assert "8 AM" in insights[0]["message"]
    assert insights[-1]["title"] == "Recommended Action"
    assert "Route 2" in insights[-1]["message"]


def test_summary_metrics(sample_analysis):
    summary = generate_operational_summary(sample_analysis)

    assert summary["method"] == "Rule-based analytics (no LLM)"
    assert summary["metrics"]["reliability_score"] == 60.0
    assert summary["metrics"]["delay_frequency_percent"] == 40.0
    assert summary["metrics"]["peak_disruption_hour"] == "8 AM"
    assert summary["metrics"]["worst_routes"] == ["Route 2", "Route 3", "Route 1"]


def test_summary_handles_empty_data():
    summary = generate_operational_summary({})

    assert summary["metrics"]["total_trips"] == 0
    assert summary["metrics"]["reliability_score"] == 0
    assert summary["metrics"]["peak_disruption_hour"] == "N/A"


def test_analytics_on_synthetic_data(monkeypatch):
    # Run the real analytics engine on the small synthetic CSV
    monkeypatch.setattr(analytics_engine, "_cached_analysis", None)
    monkeypatch.setattr(
        analytics_engine,
        "load_transit_data",
        lambda source: data_processor.load_transit_data("synthetic"),
    )

    result = analytics_engine.analyze_transit_data()

    assert result["total_trips"] == result["delayed_trips"] + result["on_time_trips"]
    for route in result["route_summary"].values():
        assert 0 <= route["reliability_score"] <= 100


def test_invalid_data_source_raises():
    with pytest.raises(ValueError):
        data_processor.load_transit_data("unknown")
