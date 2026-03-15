import pytest
from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_read_main():
    response = client.get(
        "/"
    )
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the Telugu Fake News Detector API!"}


def test_predict():
    response = client.post(
        "/predict",
        json={"text": "Some sample news here."}
    )
    assert response.status_code == 200
    assert "prediction" in response.json()
    assert response.json()["prediction"] in ["real", "fake"]
