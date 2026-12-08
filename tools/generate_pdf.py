from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether
from reportlab.lib.units import mm


def generate_manual():
    output = Path(__file__).parent.parent / "generated" / "pdf"
    output.mkdir(parents=True, exist_ok=True)
    path = output / "CLICK_Cyber_Fraud_Exhibition_Manual.pdf"
    styles = getSampleStyleSheet()
    story = [
        Paragraph("CLICK", styles["Title"]),
        Paragraph("Cyber Fraud Detection &amp; Prevention", styles["Heading1"]),
        Paragraph("MEA ENGINEERING COLLEGE", styles["Heading2"]),
        Spacer(1, 20),
        Paragraph("EDUCATIONAL DEMONSTRATION — NO REAL BANKING DATA — NO REAL CREDENTIALS", styles["Normal"]),
    ]
    sections = [
        ("1. Exhibition objective", "Teach visitors to recognize and stop common cyber fraud."),
        ("2. Audience", "General public, students, teachers, police officers and awareness volunteers."),
        ("3. Three demonstration stations", "Phishing detection, QR-code security, and UPI fraud plus fake payment identification."),
        ("4. Phishing Detection", "Ask visitors to classify fictional messages and explain urgency, sender, domain and link red flags."),
        ("5. QR-Code Security", "Scan only the local training QR codes. Explain that a QR image does not reveal the full destination."),
        ("6. UPI Fraud", "Payment requests and PIN requests are demonstrations. Never share a UPI PIN."),
        ("7. Fake Payment Identification", "A screenshot is not proof. Verify the transaction in the visitor's own account."),
        ("8. Junior volunteer instructions", "Use a clear hook, short demonstration, simple explanation and golden rule."),
        ("9. 60-second explanation format", "Explain the risk in 30 seconds, demonstrate for 20 seconds, and give the golden rule in 10 seconds."),
        ("10. Golden rules", "Stop, think and verify. Never share OTP or UPI PIN. Screenshot does not prove payment."),
        ("11. Reporting procedure", "Stop, contact the bank or payment provider, call 1930, report at cybercrime.gov.in and preserve evidence."),
        ("12. Materials checklist", "Laptop, projector, posters, printed cards, QR codes, payment examples and this manual."),
        ("13. Demonstration safety rules", "Do not collect credentials or payment data. Do not perform real transactions."),
        ("14. Frequently asked visitor questions", "No, you cannot receive money by sharing a UPI PIN. Every QR code should be checked. Screenshots are not proof."),
        ("15. Exhibition setup checklist", "Test routes, QR codes, PDFs, images, projector layout and mobile layout before opening."),
    ]
    from reportlab.lib.styles import ParagraphStyle
    heading = ParagraphStyle('CompactHeading', fontName='Helvetica-Bold', fontSize=11, leading=13, textColor=colors.HexColor('#123f79'), spaceBefore=7)
    body = ParagraphStyle('CompactBody', fontName='Helvetica', fontSize=10, leading=13, spaceAfter=3)
    story = [Paragraph('CLICK | Exhibition quick guide', styles['Title']), Paragraph('MEA Engineering College • Cyber Fraud Detection &amp; Prevention', body)]
    for title, text in sections:
        story.extend([Paragraph(title, heading), Paragraph(text, body)])
    doc = SimpleDocTemplate(str(path), pagesize=A4, rightMargin=16*mm, leftMargin=16*mm, topMargin=12*mm, bottomMargin=12*mm)
    doc.build(story)
    return str(path)

if __name__ == '__main__': generate_manual()
