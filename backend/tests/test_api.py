"""API tests: call each endpoint the way the frontend does."""
from app.api import routes_vehicles


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_dashboard_kpis_add_up(client):
    response = client.get("/dashboard")

    assert response.status_code == 200
    data = response.json()["data"]
    assert data["total_trips"] > 0
    assert data["total_trips"] == data["delayed_trips"] + data["on_time_trips"]
    assert 0 <= data["reliability_score"] <= 100


def test_insights(client):
    response = client.get("/insights")

    assert response.status_code == 200
    titles = [item["title"] for item in response.json()["insights"]]
    assert titles[0] == "Peak Disruption"
    assert titles[-1] == "Recommended Action"


def test_worst_routes_at_most_five_sorted(client):
    response = client.get("/routes/worst")

    assert response.status_code == 200
    routes = response.json()["data"]
    assert 0 < len(routes) <= 5
    scores = [r["reliability_score"] for r in routes]
    assert scores == sorted(scores)


def test_summary_is_labelled_rule_based(client):
    response = client.get("/summary")

    assert response.status_code == 200
    data = response.json()["data"]
    assert data["method"] == "Rule-based analytics (no LLM)"
    assert "agents" not in data


def test_old_summary_path_still_works(client):
    assert client.get("/crew-ai/summary").json() == client.get("/summary").json()


def test_route_shapes_are_lat_lon_pairs(client):
    response = client.get("/routes/shapes")

    assert response.status_code == 200
    shapes = response.json()["data"]
    assert shapes
    first_route = next(iter(shapes.values()))
    lat, lon = first_route[0]
    assert -90 <= lat <= 90 and -180 <= lon <= 180


def test_live_vehicles_without_network(client, monkeypatch):
    # The real endpoint calls the TTC live feed. Tests must not depend on
    # the internet, so we replace the loader with fake data.
    fake = [{"vehicle_id": "1", "trip_id": "t1", "route_id": "501",
             "latitude": 43.65, "longitude": -79.38, "timestamp": 0}]
    monkeypatch.setattr(routes_vehicles, "load_live_vehicles", lambda limit: fake)

    response = client.get("/vehicles/live")

    assert response.status_code == 200
    assert response.json()["count"] == 1
