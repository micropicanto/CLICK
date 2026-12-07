from pathlib import Path
import json
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


def generate_phishing_cards():
    root = Path(__file__).parent.parent
    output = root / "generated" / "pdf"
    output.mkdir(parents=True, exist_ok=True)
    examples = json.loads((root / "data" / "phishing_examples.json").read_text(encoding="utf-8"))
    card_path = output / "Phishing_Cards.pdf"
    c = canvas.Canvas(str(card_path), pagesize=A4)
    width, height = A4
    for index, item in enumerate(examples, 1):
        c.setFillColorRGB(1, 1, 1)
        c.rect(0, 0, width, height, fill=1)
        c.setFillColorRGB(0.05, 0.25, 0.47)
        c.rect(35, height - 100, width - 70, 65, fill=1)
        c.setFillColorRGB(1, 1, 1)
        c.setFont("Helvetica-Bold", 20)
        c.drawString(50, height - 75, "PHISHING CARD " + str(index))
        c.setFillColorRGB(0, 0, 0)
        c.setFont("Helvetica-Bold", 16)
        c.drawString(50, height - 140, "SENDER")
        c.setFont("Helvetica", 13)
        c.drawString(50, height - 160, item["sender"])
        c.setFont("Helvetica-Bold", 16)
        c.drawString(50, height - 205, "MESSAGE")
        c.setFont("Helvetica", 14)
        y = height - 230
        for line in item["message"].split(". "):
            c.drawString(50, y, line)
            y -= 24
        c.setFont("Helvetica-Bold", 18)
        c.drawString(50, 170, "Question: SAFE OR SUSPICIOUS?")
        c.rect(50, 90, 220, 55)
        c.drawString(70, 110, "SAFE")
        c.rect(width - 270, 90, 220, 55)
        c.drawString(width - 250, 110, "SUSPICIOUS")
        c.setFillColorRGB(0.7, 0.1, 0.1)
        c.setFont("Helvetica-Bold", 10)
        c.drawString(50, 40, "EDUCATIONAL DEMONSTRATION")
        c.showPage()
    c.save()

    answer_path = output / "Phishing_Cards_Answer_Sheet.pdf"
    c = canvas.Canvas(str(answer_path), pagesize=A4)
    c.setFont("Helvetica-Bold", 24)
    c.drawString(50, height - 80, "PHISHING CARD ANSWERS")
    c.setFont("Helvetica", 13)
    y = height - 130
    for item in examples:
        answer = "SAFE" if item["safe"] else "SUSPICIOUS"
        c.drawString(50, y, str(item["id"]) + ". " + answer + " — " + item["explanation"])
        y -= 48
    c.save()
    return [str(card_path), str(answer_path)]
