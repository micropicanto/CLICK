from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


POSTERS = [
    ("stop-think-verify", "STOP\nTHINK\nVERIFY"),
    ("qr-upi-pin", "QR + UPI PIN = PAYMENT"),
    ("screenshot-not-payment", "SCREENSHOT ≠ PAYMENT"),
    ("dont-trust-urgency", "DON'T TRUST URGENCY"),
    ("never-share-otp-pin", "NEVER SHARE OTP OR UPI PIN"),
    ("check-before-click", "CHECK BEFORE YOU CLICK"),
    ("cyber-fraud-call-1930", "CYBER FRAUD?\nCALL 1930"),
    ("click-mea", "CLICK\nMEA ENGINEERING COLLEGE\nCYBER FRAUD DETECTION"),
]


def generate_posters():
    output = Path(__file__).parent.parent / "generated" / "posters"
    output.mkdir(parents=True, exist_ok=True)
    files = []
    for size_name, size in (("A4", (2480, 3508)), ("A3", (3508, 4961))):
        for slug, text in POSTERS:
            image = Image.new("RGB", size, "#f4f7fb")
            draw = ImageDraw.Draw(image)
            try:
                font = ImageFont.truetype("arial.ttf", size[0] // 14)
                small = ImageFont.truetype("arial.ttf", size[0] // 35)
            except OSError:
                font = small = ImageFont.load_default()
            draw.rectangle((0, 0, size[0], size[1] // 8), fill="#123f79")
            draw.text((size[0] // 2, size[1] // 14), "EDUCATIONAL DEMONSTRATION", anchor="ma", fill="#ffffff", font=small)
            lines = text.split("\n")
            y = size[1] // 3
            for line in lines:
                box = draw.textbbox((0, 0), line, font=font)
                draw.text(((size[0] - (box[2] - box[0])) // 2, y), line, fill="#092a52", font=font)
                y += size[0] // 10
            draw.text((size[0] // 2, size[1] * 9 // 10), "NO REAL BANKING DATA • NO REAL CREDENTIALS", anchor="ma", fill="#b42318", font=small)
            path = output / (slug + "-" + size_name + ".png")
            image.save(path)
            files.append(str(path))
    return files
