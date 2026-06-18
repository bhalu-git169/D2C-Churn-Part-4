from fastapi.testclient import TestClient
from app.main import app

# Initialize the test client
client = TestClient(app)

def test_health_check():
    """Test 1: Ensure the health endpoint returns a 200 OK status."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "message": "Churn Scoring API is healthy and running."}

def test_predict_single_customer():
    """Test 2: Ensure the /predict endpoint correctly scores a valid customer payload."""
    payload = {
        "total_spend": 2500.00,
        "total_tickets": 1,
        "total_events": 5,
        "total_orders": 3
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 200
    
    # Check that the expected keys are in the response
    data = response.json()
    assert "churn_probability" in data
    assert "predicted_class" in data
    assert "risk_level" in data
    assert "risk_explanation" in data

def test_batch_predict_customers():
    """Test 3: Ensure the /batch_predict endpoint can handle multiple customers at once."""
    payload = {
        "customers": [
            {"total_spend": 100.00, "total_tickets": 3, "total_events": 1, "total_orders": 1},
            {"total_spend": 5000.00, "total_tickets": 0, "total_events": 20, "total_orders": 10}
        ]
    }
    response = client.post("/batch_predict", json=payload)
    assert response.status_code == 200
    
    # Check that it returns exactly 2 results in the array
    data = response.json()
    assert "batch_results" in data
    assert len(data["batch_results"]) == 2