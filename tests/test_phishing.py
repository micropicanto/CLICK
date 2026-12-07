import json
from pathlib import Path
from app import app


def test_phishing_examples():
    path = Path(__file__).parent.parent / "data" / "phishing_examples.json"
    examples = json.loads(path.read_text(encoding="utf-8"))
    assert len(examples) >= 10


def test_training_does_not_capture_input():
    client = app.test_client()
    response = client.post("/phishing-training", data={"username": "demo", "password": "demo"})
    assert response.status_code == 405
    assert b"TRAINING DEMONSTRATION" in client.get("/phishing-training").data
