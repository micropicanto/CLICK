from app import app


def test_home():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"PHISHING DETECTION" in response.data


def test_all_main_routes():
    client = app.test_client()
    for route in ["/phishing", "/phishing-training", "/qr-security", "/upi", "/training", "/report", "/materials", "/qr-demo/safe", "/qr-demo/training"]:
        assert client.get(route).status_code == 200


def test_404():
    assert app.test_client().get("/unknown-click-route").status_code == 404
