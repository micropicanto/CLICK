from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import json


def generate_payment_screenshots():
    root = Path(__file__).parent.parent
    cards_dir = root / "generated" / "cards"
    cards_dir.mkdir(parents=True, exist_ok=True)
    examples = json.loads((root / "data" / "upi_examples.json").read_text(encoding="utf-8"))
    files = []
    for item in examples:
        image = Image.new("RGB", (900, 550), "#f7f9fc")
        draw = ImageDraw.Draw(image)
        try:
            title_font = ImageFont.truetype("arial.ttf", 52)
            font = ImageFont.truetype("arial.ttf", 34)
            small = ImageFont.truetype("arial.ttf", 24)
        except OSError:
            title_font = font = small = ImageFont.load_default()
        draw.rounded_rectangle((30, 30, 870, 520), 24, fill="#ffffff", outline="#9db0c7", width=4)
        draw.text((70, 70), "PAYMENT INFORMATION", fill="#123f79", font=title_font)
        draw.text((70, 170), "AMOUNT: " + item["amount"], fill="#172033", font=font)
        draw.text((70, 230), "STATUS: " + item["status"], fill="#19734a" if item["safe"] else "#b42318", font=font)
        draw.text((70, 290), "TIMESTAMP: " + item["timestamp"], fill="#172033", font=font)
        draw.text((70, 350), "REFERENCE: " + (item["reference"] or "NOT SHOWN"), fill="#172033", font=font)
        draw.text((70, 455), "TRAINING DEMO — SCREENSHOT NOT PROOF", fill="#b42318", font=small)
        path = cards_dir / ("payment-training-" + str(item["id"]) + ".png")
        image.save(path)
        files.append(str(path))
    return files
