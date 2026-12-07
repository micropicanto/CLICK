from pathlib import Path
from tools.generate_qr import generate_qr_codes
from tools.generate_payment_images import generate_payment_screenshots
from tools.generate_pdf import generate_manual


def test_qr_generation():
    files = generate_qr_codes()
    assert len(files) == 2
    assert all(Path(path).is_file() for path in files)


def test_fake_payment_generation():
    files = generate_payment_screenshots()
    assert len(files) == 6
    assert all(Path(path).is_file() for path in files)


def test_pdf_generation():
    path = generate_manual()
    assert Path(path).is_file()
    assert Path(path).stat().st_size > 1000
