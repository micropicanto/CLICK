from io import BytesIO
from zipfile import ZipFile
from app import app

def test_material_downloads():
    client = app.test_client()
    assert client.get('/materials').status_code == 200
    response = client.get('/materials/download')
    assert response.status_code == 200
    with ZipFile(BytesIO(response.data)) as bundle:
        assert bundle.testzip() is None
        assert 'qr/safe-exhibition.png' in bundle.namelist()
        assert 'pdf/CLICK_Cyber_Fraud_Exhibition_Manual.pdf' in bundle.namelist()
    assert client.get('/materials/file/pdf/Phishing_Cards.pdf').status_code == 200
    assert client.get('/materials/file/../app.py').status_code == 404
    assert client.get('/generated/qr/unknown.png').status_code == 404
    assert client.get('/generated/qr/safe-exhibition.png').mimetype == 'image/png'
