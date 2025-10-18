import os
os.environ["TEST_MODE"] = "true"

import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi.testclient import TestClient
from app.main import app
from app.auth import API_TOKEN
from app.database import Base, engine

# Create tables in test database
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

client = TestClient(app)
headers = {"Authorization": f"Bearer {API_TOKEN}"}

def test_add_note():
    payload = {"patient_id": "T001", "note": "Patient reports mild fever and cough."}
    response = client.post("/add_note", json=payload, headers=headers)
    assert response.status_code == 200
    assert response.json()["message"] == "Note added successfully"

def test_search_notes():
    query = "fever"
    response = client.get(f"/search_notes?query={query}", headers=headers)
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_authentication_required():
    response = client.get("/search_notes?query=test")
    assert response.status_code == 422
