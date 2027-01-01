import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.detector import anomalies_store

pytest.fixture(autouse=True)
def clear_anomalies_store():
    anomalies_store.clear()
    yield
    anomalies_store.clear()

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_normal_log_not_stored():
    log_entry = {
        "timestamp": "2026-12-31T12:00:00Z",
        "level": "INFO",
        "source": "auth_service",
        "message": "User logged in successfully",
        "ip_address": "192.168.1.1"
    }
    response = client.post("/log", json=log_entry)
    assert response.status_code == 200
    assert response.json()["is_anomaly"] == False
    assert client.get("/anomalies").json()["count"] == 0

def test_anomalous_log_detected_and_listed():
    log_entry = {
        "timestamp": "2026-12-31T12:00:00Z",
        "level": "ERROR",
        "source": "sshd",
        "message": "Failed password for root from 192.168.1.2",
        "ip_address": "192.168.1.2"
    }
    response = client.post("/log", json=log_entry)
    assert response.status_code == 200
    assert response.json()["is_anomaly"] == True

    anomalies = client.get("/anomalies").json()
    assert anomalies["count"] == 1
    assert anomalies["items"][0]["log_entry"]["source"] == "sshd"

def test_invalid_log_entry():
    response = client.post("/log", json={"level": "ERROR"})
    assert response.status_code == 422