from pathlib import Path
import qrcode


def generate_qr_codes():
    output = Path(__file__).parent.parent / "generated" / "qr"
    output.mkdir(parents=True, exist_ok=True)
    destinations = {
        "safe-exhibition.png": "http://127.0.0.1:5000/qr-demo/safe",
        "training-qr.png": "http://127.0.0.1:5000/qr-demo/training",
    }
    files = []
    for filename, destination in destinations.items():
        path = output / filename
        qrcode.make(destination).save(path)
        files.append(str(path))
    return files
