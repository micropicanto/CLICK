from tools.generate_qr import generate_qr_codes
from tools.generate_posters import generate_posters
from tools.generate_pdf import generate_manual
from tools.generate_phishing_cards import generate_phishing_cards
from tools.generate_payment_images import generate_payment_screenshots


def generate_all():
    files = []
    files += generate_qr_codes()
    files += generate_posters()
    files.append(generate_manual())
    files += generate_phishing_cards()
    files += generate_payment_screenshots()
    return files
