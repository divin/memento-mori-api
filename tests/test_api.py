"""API contract tests: the /life-stats endpoint and the health check."""

from fastapi.testclient import TestClient

from memento_mori_api.main import app

client = TestClient(app)


def test_life_stats_shape():
    response = client.post(
        "/life-stats",
        json={"birthday": "1990-01-01", "life_expectancy": 80},
    )
    assert response.status_code == 200
    body = response.json()
    assert set(body) == {"weeks_left", "percentage_lived"}
    assert isinstance(body["weeks_left"], int)
    assert body["weeks_left"] >= 0
    assert 0 <= body["percentage_lived"] <= 100


def test_life_stats_rejects_invalid_body():
    response = client.post(
        "/life-stats",
        json={"birthday": "not-a-date", "life_expectancy": 80},
    )
    assert response.status_code == 422
