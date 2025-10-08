from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_claim():
    payload = {
        "service_date": "2024-01-01",
        "submitted_procedure": "D0210",
        "plan_group": "GRP-1000",
        "subscriber_number": "12345",
        "provider_npi": "1234567890",
        "provider_fees": "$100.00",
        "allowed_fees": "$50.00",
        "member_coinsurance": "$10.00",
        "member_copay": "$5.00"
    }
    response = client.post("/claims/", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "claim_id" in data
    assert data["net_fee"] == 65.0
