from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["mensaje"] == "API de predicción de ventas funcionando"

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_predict_sin_api_key():
    response = client.post("/predict", json={
        "product": "laptop",
        "quantity": 3,
        "price": 15000.0
    })
    assert response.status_code == 403

def test_predict_con_api_key():
    response = client.post("/predict",
        json={
            "product": "laptop",
            "quantity": 3,
            "price": 15000.0
        },
        headers={"X-API-Key": "mi_clave_secreta_123"}
    )
    assert response.status_code == 200
    assert "predicted_total" in response.json()