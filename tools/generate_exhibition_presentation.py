"""Generate the expanded CLICK exhibition slideshow and live-site QR images."""

from pathlib import Path

import qrcode
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt


ROOT = Path(__file__).resolve().parent.parent
BASE_URL = "https://click-j5xn.onrender.com"
OUT = ROOT / "CLICK_Exhibition_Slideshow_Final.pptx"
QR_DIR = ROOT / "generated" / "presentation" / "qr"
PAYMENT_DIR = ROOT / "generated" / "cards"
POSTER_DIR = ROOT / "generated" / "posters"

NAVY = RGBColor(9, 42, 82)
BLUE = RGBColor(18, 63, 121)
INK = RGBColor(23, 32, 51)
MUTED = RGBColor(82, 98, 120)
PALE = RGBColor(240, 245, 251)
LINE = RGBColor(213, 224, 237)
YELLOW = RGBColor(242, 201, 76)
GREEN = RGBColor(25, 115, 74)
RED = RGBColor(180, 35, 24)
WHITE = RGBColor(255, 255, 255)
PALE_RED = RGBColor(255, 239, 237)
PALE_GREEN = RGBColor(234, 247, 239)
PALE_YELLOW = RGBColor(255, 249, 224)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


def make_qr(name, route):
    QR_DIR.mkdir(parents=True, exist_ok=True)
    path = QR_DIR / (name + ".png")
    qr = qrcode.QRCode(version=None, box_size=10, border=4)
    qr.add_data(BASE_URL + route)
    qr.make(fit=True)
    qr.make_image(fill_color="black", back_color="white").save(path)
    return path


def make_external_qr(name, url):
    QR_DIR.mkdir(parents=True, exist_ok=True)
    path = QR_DIR / (name + ".png")
    qr = qrcode.QRCode(version=None, box_size=10, border=4)
    qr.add_data(url)
    qr.make(fit=True)
    qr.make_image(fill_color="black", back_color="white").save(path)
    return path


def shape(slide, x, y, w, h, fill, rounded=True, line_color=None):
    kind = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    result = slide.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
    result.fill.solid()
    result.fill.fore_color.rgb = fill
    if line_color:
        result.line.color.rgb = line_color
    else:
        result.line.fill.background()
    return result


def text(slide, x, y, w, h, value, size=18, color=INK, bold=False,
         align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.MIDDLE, font="Arial"):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = box.text_frame
    frame.clear()
    frame.word_wrap = True
    frame.vertical_anchor = valign
    frame.margin_left = Inches(0.06)
    frame.margin_right = Inches(0.06)
    frame.margin_top = Inches(0.03)
    frame.margin_bottom = Inches(0.03)
    paragraph = frame.paragraphs[0]
    paragraph.alignment = align
    paragraph.space_after = Pt(0)
    run = paragraph.add_run()
    run.text = value
    run.font.name = font
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    return box


def title_slide(title, section="CLICK • MEA ENGINEERING COLLEGE"):
    slide = prs.slides.add_slide(BLANK)
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = WHITE
    shape(slide, 0, 0, 13.333, 0.16, BLUE, False)
    text(slide, 0.62, 0.29, 11.8, 0.22, section.upper(), 10, BLUE, True)
    text(slide, 0.62, 0.59, 12.0, 0.62, title, 28, NAVY, True)
    shape(slide, 0.62, 7.07, 12.08, 0.018, LINE, False)
    text(slide, 0.65, 7.12, 10.8, 0.19,
         "EDUCATIONAL DEMONSTRATION  •  NO REAL BANKING DATA  •  NO REAL CREDENTIALS",
         8, MUTED)
    text(slide, 12.03, 7.1, 0.55, 0.2, str(len(prs.slides)).zfill(2),
         9, MUTED, align=PP_ALIGN.RIGHT)
    return slide


def card(slide, x, y, w, h, heading, body, accent=BLUE,
         fill=PALE, heading_size=17, body_size=14):
    shape(slide, x, y, w, h, fill)
    shape(slide, x, y, 0.09, h, accent, False)
    text(slide, x + 0.22, y + 0.1, w - 0.38, 0.38, heading,
         heading_size, accent, True)
    text(slide, x + 0.22, y + 0.53, w - 0.4, h - 0.62, body,
         body_size, INK, valign=MSO_ANCHOR.TOP)


def bullet_list(slide, x, y, w, items, size=17, spacing=0.48,
                accent=BLUE, color=INK):
    for index, item in enumerate(items):
        yy = y + index * spacing
        text(slide, x, yy, 0.25, 0.35, "•", size + 2, accent, True)
        text(slide, x + 0.3, yy, w - 0.3, 0.4, item, size, color)


def image(slide, path, x, y, w=None, h=None):
    path = Path(path)
    if path.exists():
        options = {}
        if w is not None:
            options["width"] = Inches(w)
        if h is not None:
            options["height"] = Inches(h)
        return slide.shapes.add_picture(str(path), Inches(x), Inches(y), **options)
    return None


# 01 — Cover and live entry QR
slide = prs.slides.add_slide(BLANK)
slide.background.fill.solid()
slide.background.fill.fore_color.rgb = NAVY
shape(slide, 0, 0, 13.333, 0.2, YELLOW, False)
text(slide, 0.85, 0.75, 7.3, 0.36, "MEA ENGINEERING COLLEGE", 16, WHITE, True)
text(slide, 0.82, 1.38, 7.4, 0.9, "CLICK", 62, WHITE, True)
text(slide, 0.87, 2.38, 7.45, 1.18,
     "Cyber Fraud Detection\n& Prevention", 33, WHITE, True)
text(slide, 0.9, 3.95, 7.4, 0.55, "STOP  •  THINK  •  VERIFY", 23, YELLOW, True)
text(slide, 0.9, 4.7, 7.2, 0.75,
     "An interactive exhibition that turns cyber-safety advice into practical decisions.", 19, WHITE)
shape(slide, 9.0, 1.15, 3.15, 3.85, BLUE)
image(slide, make_qr("live-home", "/"), 9.72, 1.42, 1.72, 1.72)
text(slide, 9.22, 3.28, 2.7, 0.45, "SCAN: LIVE WEBSITE", 14, WHITE, True, PP_ALIGN.CENTER)
text(slide, 9.22, 3.84, 2.7, 0.65, BASE_URL, 10, WHITE, align=PP_ALIGN.CENTER)
text(slide, 9.22, 4.57, 2.7, 0.25, "Internet required for this hosted link", 9, WHITE, align=PP_ALIGN.CENTER)
text(slide, 0.9, 6.65, 11.7, 0.28,
     "EDUCATIONAL DEMONSTRATION  •  NO REAL CREDENTIALS  •  NO REAL TRANSACTIONS",
     11, WHITE, True)

# 02 — Full theme
slide = title_slide("One exhibition, five connected fraud themes", "The purpose")
topics = [
    ("UPI FRAUD", "Understand risky payment requests and PIN misuse.", RED),
    ("QR SECURITY", "Check the destination before continuing.", YELLOW),
    ("FAKE PAYMENT", "Do not trust screenshots as proof of credit.", GREEN),
    ("PHISHING", "Recognize deceptive messages and credential requests.", BLUE),
    ("SUSPICIOUS LINKS", "Read the real web address before opening.", RED),
]
for i, (head, body, accent) in enumerate(topics):
    x = 0.75 + (i % 3) * 4.15
    y = 1.55 + (i // 3) * 2.22
    if i == 4:
        x = 4.9
    card(slide, x, y, 3.7, 1.72, head, body, accent, heading_size=16, body_size=14)
text(slide, 0.9, 6.35, 11.6, 0.35,
     "The goal is not fear. It is a pause, a check, and a safer choice.", 19, NAVY, True, PP_ALIGN.CENTER)

# 03 — Audience and goals
slide = title_slide("Who the exhibition is for—and what they should learn")
card(slide, 0.85, 1.6, 5.55, 3.35, "VISITORS",
     "General public • students • teachers\nPolice officers • cyber-awareness volunteers\n\nLarge text, touch-friendly activities and plain-language explanations.",
     BLUE, heading_size=18, body_size=17)
card(slide, 6.85, 1.6, 5.55, 3.35, "LEARNING OUTCOMES",
     "Pause when pressured.\nCheck links and QR destinations.\nKeep OTPs and UPI PINs private.\nVerify a payment in your own account.\nKnow where to report suspected fraud.",
     GREEN, heading_size=18, body_size=17)
text(slide, 0.95, 5.55, 11.3, 0.62,
     "Exhibition target: a clear, useful interaction in under 60 seconds per visitor.",
     20, NAVY, True, PP_ALIGN.CENTER)

# 04 — Safety promise
slide = title_slide("Safety promise: this is awareness training, not a real attack")
card(slide, 0.8, 1.6, 3.85, 2.55, "WE NEVER COLLECT",
     "Real usernames\nReal passwords\nOTPs or UPI PINs\nBank, card or account details",
     RED, PALE_RED, 17, 16)
card(slide, 4.75, 1.6, 3.85, 2.55, "WE NEVER PERFORM",
     "Banking connections\nUPI transactions\nAutomatic messages\nMalware or remote access",
     BLUE, PALE, 17, 16)
card(slide, 8.7, 1.6, 3.85, 2.55, "ALL EXAMPLES ARE",
     "Fictional\nLocal or publicly hosted awareness pages\nClearly marked training demos\nNon-transactional",
     GREEN, PALE_GREEN, 17, 16)
shape(slide, 1.2, 4.85, 10.9, 0.95, NAVY)
text(slide, 1.4, 5.07, 10.5, 0.46,
     "EDUCATIONAL DEMONSTRATION  •  NO REAL BANKING DATA  •  NO REAL CREDENTIALS",
     17, WHITE, True, PP_ALIGN.CENTER)

# 05 — Website route map without extra QR codes
slide = title_slide("Live website pages • visit a station directly")
route_cards = [
    ("HOME", "/", "Project overview"),
    ("PHISHING", "/phishing", "Spot-the-phish quiz"),
    ("QR SECURITY", "/qr-security", "QR destinations + sticker demo"),
    ("UPI", "/upi", "Payment request + screenshots"),
    ("VOLUNTEER", "/training", "Junior scripts + 60-second timer"),
    ("REPORTING", "/report", "1930 + reporting steps"),
]
for i, (head, route, caption) in enumerate(route_cards):
    x = 0.72 + (i % 3) * 4.14
    y = 1.48 + (i // 3) * 2.05
    tile = shape(slide, x, y, 3.75, 1.65, PALE)
    tile.click_action.hyperlink.address = BASE_URL + route
    title_box = text(slide, x + 0.18, y + 0.16, 3.35, 0.38, head, 16, BLUE, True)
    title_box.click_action.hyperlink.address = BASE_URL + route
    text(slide, x + 0.18, y + 0.58, 3.35, 0.36, caption, 13, INK)
    url_box = text(slide, x + 0.18, y + 1.1, 3.35, 0.3, BASE_URL + route, 9, MUTED)
    url_box.click_action.hyperlink.address = BASE_URL + route
text(slide, 0.9, 5.88, 11.4, 0.5,
     "Scan the homepage QR on slide 1; these station names and URLs are clickable.",
     14, NAVY, True, PP_ALIGN.CENTER)

# 06 — remaining live pages without extra QR codes
slide = title_slide("More live pages • safe training and exhibition materials")
for x, heading, route, caption, accent in [
    (1.0, "PHISHING TRAINING", "/phishing-training",
     "Harmless fictional login-awareness simulation", RED),
    (7.0, "MATERIALS", "/materials",
     "Generate local exhibition posters, PDFs and cards", BLUE),
]:
    tile = shape(slide, x, 1.75, 5.3, 1.6, PALE)
    tile.click_action.hyperlink.address = BASE_URL + route
    title_box = text(slide, x + 0.22, 1.92, 4.85, 0.35, heading, 17, accent, True)
    title_box.click_action.hyperlink.address = BASE_URL + route
    text(slide, x + 0.22, 2.34, 4.85, 0.4, caption, 14, INK)
    url_box = text(slide, x + 0.22, 2.86, 4.85, 0.28, BASE_URL + route, 9, MUTED)
    url_box.click_action.hyperlink.address = BASE_URL + route
text(slide, 1.0, 4.05, 11.3, 0.48,
     "All routes share the same hosted site: " + BASE_URL,
     18, NAVY, True, PP_ALIGN.CENTER)
card(slide, 1.0, 4.85, 5.3, 1.0, "TRAINING SAFETY",
     "Never enter real credentials into a demonstration.", RED, PALE_RED, 14, 13)
card(slide, 7.0, 4.85, 5.3, 1.0, "MATERIAL GENERATION",
     "The hosted service may take a moment to wake if idle.", BLUE, PALE, 14, 13)

# 07 — three stations
slide = title_slide("Three simple stations combine the allocated themes")
card(slide, 0.78, 1.6, 3.82, 3.6, "01  PHISHING DETECTION",
     "Spot deceptive messages.\n\nIncludes suspicious-link clues and a harmless fictional login simulation.",
     BLUE, heading_size=17, body_size=16)
card(slide, 4.75, 1.6, 3.82, 3.6, "02  QR CODE SECURITY",
     "Compare two local training destinations.\n\nReveal a simulated QR sticker replacement and explain destination checking.",
     YELLOW, heading_size=17, body_size=16)
card(slide, 8.72, 1.6, 3.82, 3.6, "03  UPI + FAKE PAYMENT",
     "Judge a payment request, a PIN scam and fictional payment screenshots.\n\nVerify in your own account.",
     GREEN, heading_size=17, body_size=16)
text(slide, 1, 5.75, 11.3, 0.48,
     "Each station has one clear hook, one short demo, one explanation and one golden rule.",
     17, NAVY, True, PP_ALIGN.CENTER)

# 08 — phishing activity flow
slide = title_slide("Station 1 • SPOT THE PHISH: how the activity works", "Phishing detection")
steps = [
    ("1", "READ", "Sender • subject • message • link"),
    ("2", "CHOOSE", "SAFE or SUSPICIOUS"),
    ("3", "REVEAL", "Correct answer and red flags"),
    ("4", "REMEMBER", "Stop and verify before clicking"),
]
for i, (number, heading, body) in enumerate(steps):
    x = 0.75 + i * 3.17
    shape(slide, x, 2.05, 2.8, 2.1, PALE)
    shape(slide, x + 0.18, 2.28, 0.6, 0.6, BLUE if i < 3 else GREEN)
    text(slide, x + 0.18, 2.34, 0.6, 0.42, number, 19, WHITE, True, PP_ALIGN.CENTER)
    text(slide, x + 0.9, 2.32, 1.72, 0.42, heading, 18, NAVY, True)
    text(slide, x + 0.24, 3.08, 2.35, 0.8, body, 15, INK, align=PP_ALIGN.CENTER)
text(slide, 1.0, 4.85, 11.25, 0.65,
     "10 fictional examples • one message at a time • score remains in browser memory only",
     18, BLUE, True, PP_ALIGN.CENTER)
text(slide, 1.0, 5.75, 11.25, 0.5,
     "No participant name or personal information is required or saved.", 16, MUTED, align=PP_ALIGN.CENTER)

# 09 — fictional phishing message
slide = title_slide("Phishing example • urgency is a warning sign", "Station 1")
shape(slide, 0.85, 1.55, 7.4, 3.85, PALE)
text(slide, 1.15, 1.77, 6.7, 0.32, "FICTIONAL MESSAGE — DEMO ONLY", 12, BLUE, True)
text(slide, 1.15, 2.25, 6.75, 0.35, "From: support@demo-kyc.example", 15, MUTED, True)
text(slide, 1.15, 2.7, 6.75, 0.36, "Subject: KYC update required", 17, NAVY, True)
text(slide, 1.15, 3.18, 6.65, 1.0,
     "“Your demo account will be blocked in 24 hours. Update your KYC now.”",
     21, INK, True, valign=MSO_ANCHOR.TOP)
text(slide, 1.15, 4.55, 6.65, 0.35, "Training link: demo-kyc.example/update", 13, RED, True)
card(slide, 8.65, 1.55, 3.75, 1.2, "URGENT THREAT", "“Blocked in 24 hours” pressures the reader.", RED, PALE_RED, 14, 13)
card(slide, 8.65, 2.95, 3.75, 1.2, "UNEXPECTED LINK", "Do not use a message link to verify an account.", YELLOW, PALE_YELLOW, 14, 13)
card(slide, 8.65, 4.35, 3.75, 1.2, "CHECK INDEPENDENTLY", "Use a trusted app or known official address.", GREEN, PALE_GREEN, 14, 13)
text(slide, 1.0, 5.9, 11.3, 0.38,
     "A real-looking message is not proof of a real request.", 17, NAVY, True, PP_ALIGN.CENTER)

# 10 — all ten examples
slide = title_slide("The phishing quiz covers ten familiar message themes", "Station 1")
categories = [
    "Fake KYC update", "Fake bank warning", "Fake parcel delivery", "Fake job offer",
    "Fake social-media security alert", "Fake refund", "Fake account suspension",
    "Fake customer-care message", "Fake prize", "Fake government-style warning",
]
for i, value in enumerate(categories):
    col = i % 2
    row = i // 2
    x = 1.0 + col * 5.95
    y = 1.55 + row * 0.83
    shape(slide, x, y, 5.3, 0.61, PALE)
    text(slide, x + 0.17, y + 0.08, 0.45, 0.38, str(i + 1).zfill(2), 14, BLUE, True)
    text(slide, x + 0.74, y + 0.07, 4.35, 0.4, value, 16, INK, True)
text(slide, 1.0, 6.05, 11.2, 0.43,
     "Some messages are ordinary examples too: the lesson is to assess the clues, not panic.",
     15, MUTED, align=PP_ALIGN.CENTER)

# 11 — red-flag matrix
slide = title_slide("Phishing red flags • teach visitors what to notice", "Station 1")
flags = [
    "Urgent language", "Suspicious sender", "Suspicious domain", "OTP request",
    "PIN request", "Generic greeting", "Unexpected link", "Threatening language",
    "Spelling / formatting issues", "Unexpected attachment",
]
for i, value in enumerate(flags):
    col = i % 2
    row = i // 2
    x = 1.0 + col * 5.9
    y = 1.5 + row * 0.88
    shape(slide, x, y, 5.15, 0.62, PALE_RED if i in (0, 3, 4, 7) else PALE)
    text(slide, x + 0.18, y + 0.09, 0.3, 0.38, "!", 16, RED, True, PP_ALIGN.CENTER)
    text(slide, x + 0.62, y + 0.08, 4.3, 0.4, value, 16, INK, True)
text(slide, 1.0, 6.1, 11.2, 0.4,
     "One clue is a reason to pause—not a guarantee by itself. Verify using a trusted route.",
     15, NAVY, True, PP_ALIGN.CENTER)

# 12 — suspicious links
slide = title_slide("Suspicious-link analysis • inspect before opening", "Station 1")
shape(slide, 0.85, 1.65, 11.65, 1.2, PALE)
text(slide, 1.1, 1.9, 11.1, 0.55,
     "https:// account-check . demo-kyc . example / login", 23, NAVY, True, PP_ALIGN.CENTER)
parts = [
    ("SCHEME", "https://", BLUE, "Connection method; HTTPS alone does not prove a site is trustworthy."),
    ("HOST", "demo-kyc.example", RED, "Read the actual domain. Look for unfamiliar names or look-alikes."),
    ("PATH", "/login", YELLOW, "A login page reached unexpectedly deserves caution."),
]
for i, (head, sample, accent, body) in enumerate(parts):
    x = 0.85 + i * 4.05
    card(slide, x, 3.25, 3.7, 1.85, head + "  " + sample, body, accent, heading_size=14, body_size=13)
bullet_list(slide, 1.0, 5.45, 11.2, [
    "Do not open suspicious links just to investigate them.",
    "Avoid submitting a URL to a scanner unless you explicitly choose a trusted service.",
], 14, 0.52, RED)

# 13 — safe training login
slide = title_slide("Safe phishing simulation • a fictional login page", "Station 1")
shape(slide, 0.9, 1.55, 5.05, 3.95, PALE)
shape(slide, 1.32, 1.9, 4.2, 0.62, BLUE)
text(slide, 1.48, 2.03, 3.9, 0.34, "Demo Secure Account", 18, WHITE, True, PP_ALIGN.CENTER)
text(slide, 1.48, 2.83, 3.9, 0.3, "Username", 13, MUTED, True)
shape(slide, 1.45, 3.17, 3.88, 0.52, WHITE, line_color=LINE)
text(slide, 1.48, 3.85, 3.9, 0.3, "Password", 13, MUTED, True)
shape(slide, 1.45, 4.18, 3.88, 0.52, WHITE, line_color=LINE)
shape(slide, 1.45, 4.86, 3.88, 0.45, RED)
text(slide, 1.55, 4.91, 3.68, 0.32, "TRAINING ONLY — DO NOT USE REAL DATA", 10, WHITE, True, PP_ALIGN.CENTER)
card(slide, 6.55, 1.55, 5.6, 1.3, "NO NETWORK SUBMISSION",
     "Form submission is prevented in the browser; the fields are immediately cleared.", GREEN, PALE_GREEN, 16, 14)
card(slide, 6.55, 3.05, 5.6, 1.3, "WHAT THE VISITOR LEARNS",
     "Unexpected login • suspicious destination • urgency • credential request.", RED, PALE_RED, 16, 14)
text(slide, 6.75, 4.8, 5.2, 0.72,
     "If someone entered anything, show the training warning—do not keep or transmit it.",
     16, NAVY, True, PP_ALIGN.CENTER)

# 14 — QR live station with two destination QRs
slide = title_slide("Station 2 • QR security: two similar-looking codes, two destinations")
qr_a = make_qr("qr-demo-safe", "/qr-demo/safe")
qr_b = make_qr("qr-demo-training", "/qr-demo/training")
for x, qr, heading, route, caption, accent in [
    (1.0, qr_a, "QR A • SAFE LOCAL INFO", "/qr-demo/safe", "MEA CLICK Exhibition Information", GREEN),
    (6.85, qr_b, "QR B • TRAINING PAGE", "/qr-demo/training", "A reminder to check the destination", YELLOW),
]:
    shape(slide, x, 1.55, 5.35, 3.75, PALE)
    image(slide, qr, x + 0.28, 1.92, 2.35, 2.35)
    text(slide, x + 2.8, 2.0, 2.28, 0.62, heading, 17, accent, True)
    text(slide, x + 2.8, 2.9, 2.28, 0.8, caption, 15, INK)
    text(slide, x + 2.8, 4.0, 2.25, 0.8, BASE_URL + route, 10, BLUE)
text(slide, 1.0, 5.7, 11.3, 0.6,
     "The QR artwork can look alike while the encoded destination differs. Preview before opening.",
     17, NAVY, True, PP_ALIGN.CENTER)

# 15 — QR destination flow
slide = title_slide("QR demonstration • make the invisible destination visible", "Station 2")
flow = [
    ("QR CODE", "The printed pattern"),
    ("DECODE", "A phone reads the encoded value"),
    ("DESTINATION", "Inspect the address"),
    ("DECISION", "Continue only if expected"),
]
for i, (head, body) in enumerate(flow):
    x = 0.65 + i * 3.17
    shape(slide, x, 2.0, 2.55, 2.15, PALE)
    text(slide, x + 0.12, 2.35, 2.3, 0.42, head, 17, BLUE, True, PP_ALIGN.CENTER)
    text(slide, x + 0.22, 3.0, 2.1, 0.78, body, 15, INK, align=PP_ALIGN.CENTER)
    if i < 3:
        text(slide, x + 2.62, 2.82, 0.48, 0.46, "→", 25, YELLOW, True, PP_ALIGN.CENTER)
card(slide, 1.1, 4.75, 5.2, 1.15, "EXPLAIN",
     "The QR image itself does not reveal the full destination.", BLUE,
     heading_size=16, body_size=14)
card(slide, 7.0, 4.75, 5.2, 1.15, "PRACTISE",
     "Check the previewed URL before opening or entering information.", GREEN,
     heading_size=16, body_size=14)

# 16 — sticker replacement diagram
slide = title_slide("QR sticker fraud • a counter-top demonstration", "Station 2")
shape(slide, 0.85, 1.65, 5.2, 3.75, RGBColor(224, 235, 245))
shape(slide, 0.85, 1.65, 5.2, 0.52, NAVY, False)
text(slide, 1.08, 1.75, 4.7, 0.28, "MEA CANTEEN  •  SCAN TO PAY", 16, WHITE, True, PP_ALIGN.CENTER)
shape(slide, 2.35, 2.55, 2.2, 2.25, WHITE, line_color=GREEN)
text(slide, 2.55, 3.15, 1.8, 0.78, "LEGITIMATE\nQR", 18, GREEN, True, PP_ALIGN.CENTER)
text(slide, 6.25, 3.0, 0.8, 0.55, "→", 30, MUTED, True, PP_ALIGN.CENTER)
shape(slide, 7.25, 1.65, 5.2, 3.75, RGBColor(224, 235, 245))
shape(slide, 7.25, 1.65, 5.2, 0.52, NAVY, False)
text(slide, 7.48, 1.75, 4.7, 0.28, "SIMULATED STICKER REPLACEMENT", 15, WHITE, True, PP_ALIGN.CENTER)
shape(slide, 8.75, 2.55, 2.2, 2.25, PALE_RED, line_color=RED)
text(slide, 8.95, 3.15, 1.8, 0.78, "TRAINING\nFAKE QR", 18, RED, True, PP_ALIGN.CENTER)
text(slide, 1.1, 5.75, 11.1, 0.5,
     "Training message: fraudsters may cover a legitimate merchant QR with a different code.",
     17, NAVY, True, PP_ALIGN.CENTER)

# 17 — QR+PIN principle
slide = title_slide("QR + UPI PIN = PAYMENT • understand the action", "Station 2")
shape(slide, 0.95, 1.6, 11.45, 1.35, PALE_YELLOW)
text(slide, 1.25, 1.82, 10.85, 0.82, "QR + UPI PIN = PAYMENT", 31, RED, True, PP_ALIGN.CENTER)
card(slide, 0.95, 3.35, 5.3, 1.85, "TO PAY",
     "Scanning a payment QR and authorizing the payment with your PIN can send money.",
     RED, PALE_RED, 17, 16)
card(slide, 7.1, 3.35, 5.3, 1.85, "TO RECEIVE",
     "You do not need to enter your UPI PIN to receive money or a refund.",
     GREEN, PALE_GREEN, 17, 16)
text(slide, 1.1, 5.75, 11.0, 0.55,
     "Never enter a PIN for receiving money, refunds, supposed verification or a KYC update.",
     16, NAVY, True, PP_ALIGN.CENTER)

# 18 — payment request
slide = title_slide("Station 3 • payment request: approve or decline?", "UPI fraud")
shape(slide, 1.0, 1.55, 5.1, 3.85, PALE)
text(slide, 1.35, 1.85, 4.4, 0.4, "FICTIONAL PAYMENT REQUEST", 14, BLUE, True, PP_ALIGN.CENTER)
text(slide, 1.35, 2.47, 4.4, 0.75, "₹5,000", 40, NAVY, True, PP_ALIGN.CENTER)
text(slide, 1.35, 3.32, 4.4, 0.46, "From: Demo User", 19, INK, align=PP_ALIGN.CENTER)
shape(slide, 1.45, 4.15, 1.8, 0.64, RED)
text(slide, 1.55, 4.29, 1.6, 0.34, "APPROVE", 15, WHITE, True, PP_ALIGN.CENTER)
shape(slide, 3.75, 4.15, 1.8, 0.64, GREEN)
text(slide, 3.85, 4.29, 1.6, 0.34, "DECLINE", 15, WHITE, True, PP_ALIGN.CENTER)
card(slide, 6.75, 1.55, 5.45, 1.45, "APPROVING",
     "May authorize money to leave your account. Read the request carefully.", RED, PALE_RED, 17, 15)
card(slide, 6.75, 3.25, 5.45, 1.45, "DECLINING",
     "A safer choice if you did not expect the request or do not understand it.", GREEN, PALE_GREEN, 17, 15)
text(slide, 1.0, 5.85, 11.2, 0.45,
     "TRAINING SIMULATION • No real request, approval or transaction occurs.", 16, NAVY, True, PP_ALIGN.CENTER)

# 19 — PIN scam conversation
slide = title_slide("UPI PIN scam • receiving money never requires sharing your PIN", "UPI fraud")
shape(slide, 1.05, 1.55, 7.15, 1.38, PALE)
text(slide, 1.42, 1.82, 6.4, 0.82,
     "“Give me your UPI PIN. I am sending you money.”",
     22, INK, True, PP_ALIGN.CENTER)
shape(slide, 4.85, 3.25, 3.5, 0.78, PALE_GREEN)
text(slide, 5.0, 3.43, 3.2, 0.4, "CORRECT CHOICE: SCAM", 18, GREEN, True, PP_ALIGN.CENTER)
shape(slide, 1.05, 4.4, 11.15, 1.1, NAVY)
text(slide, 1.3, 4.64, 10.65, 0.55, "PIN = PAY  •  KEEP IT SECRET", 25, WHITE, True, PP_ALIGN.CENTER)
text(slide, 1.15, 5.85, 10.9, 0.42,
     "Never share a PIN or OTP with a caller, message sender or supposed helper.",
     16, RED, True, PP_ALIGN.CENTER)

# 20 — fake payment scene
slide = title_slide("Fake payment identification • the marketplace scenario", "Station 3")
shape(slide, 0.95, 1.6, 6.25, 3.75, PALE)
text(slide, 1.3, 1.92, 5.6, 0.42, "SELLER", 13, BLUE, True)
text(slide, 1.3, 2.35, 5.6, 0.55, "Phone for ₹25,000", 23, NAVY, True)
text(slide, 1.3, 3.18, 5.6, 0.38, "BUYER", 13, BLUE, True)
text(slide, 1.3, 3.6, 5.6, 0.62, "“I have paid. Here is my screenshot.”", 20, INK, True)
text(slide, 1.3, 4.6, 5.6, 0.4, "Choose: release product or verify first?", 17, RED, True)
card(slide, 7.65, 1.6, 4.55, 1.5, "RISKY CHOICE",
     "Release goods based only on the buyer's screenshot.", RED, PALE_RED, 16, 15)
card(slide, 7.65, 3.38, 4.55, 1.5, "SAFER CHOICE",
     "Open your own bank/UPI app and check the account credit.", GREEN, PALE_GREEN, 16, 15)
text(slide, 1.05, 5.85, 11.2, 0.46,
     "The app never connects to banking or verifies a real payment.", 16, MUTED, align=PP_ALIGN.CENTER)

# 21 — six screenshot gallery
slide = title_slide("Fake-payment gallery • six fictional training screenshots", "Station 3")
gallery = [
    ("Missing bank verification", 1),
    ("Complete-looking training example", 2),
    ("Missing reference ID", 3),
    ("Readable training example", 4),
    ("Pending status / altered clues", 5),
    ("Missing timestamp", 6),
]
for i, (caption, number) in enumerate(gallery):
    col = i % 3
    row = i // 3
    x = 0.72 + col * 4.18
    y = 1.4 + row * 2.58
    image(slide, PAYMENT_DIR / ("payment-training-" + str(number) + ".png"),
          x, y, 3.7)
    text(slide, x, y + 2.28, 3.7, 0.36,
         caption + "  •  TRAINING DEMO", 11, RED if number in (1, 3, 5, 6) else GREEN,
         True, PP_ALIGN.CENTER)

# 22 — forensic checklist
slide = title_slide("Forensic view • what can a screenshot tell you?", "Station 3")
checklist = [
    ("AMOUNT", "Does it match the agreed amount?"),
    ("STATUS", "Is it complete, pending or unclear?"),
    ("TIMESTAMP", "Is a date and time shown and plausible?"),
    ("REFERENCE ID", "Is transaction information present?"),
    ("PAYMENT INFORMATION", "Is the context consistent?"),
    ("VISUAL CHECKS", "Look for unusual fonts, layout or altered values."),
]
for i, (head, body) in enumerate(checklist):
    col = i % 2
    row = i // 2
    x = 0.92 + col * 6.0
    y = 1.52 + row * 1.35
    card(slide, x, y, 5.45, 1.08, head, body, BLUE if i % 2 == 0 else YELLOW,
         heading_size=14, body_size=13)
shape(slide, 1.0, 5.85, 11.25, 0.55, PALE_RED)
text(slide, 1.2, 5.95, 10.85, 0.35,
     "SCREENSHOT ≠ PAYMENT  •  Verify the transaction in your own bank/UPI app.",
     17, RED, True, PP_ALIGN.CENTER)

# 23 — how to run each station
slide = title_slide("Junior volunteer scripts • one hook, one demo, one rule", "Volunteer training")
scripts = [
    ("PHISHING",
     "HOOK  “Can you spot which message is fake?”\nDEMO  Show one message.\nEXPLAIN  Point out urgency, sender and link.\nRULE  Stop and verify before clicking.",
     BLUE),
    ("QR SECURITY",
     "HOOK  “Do these QR codes look different?”\nDEMO  Show a training QR destination.\nEXPLAIN  Make the URL visible.\nRULE  Check where it leads.",
     YELLOW),
    ("UPI + PAYMENT",
     "HOOK  “Did this person actually receive the money?”\nDEMO  Show a request or screenshot.\nEXPLAIN  Verify independently.\nRULE  Check your own account.",
     GREEN),
]
for i, (head, body, accent) in enumerate(scripts):
    x = 0.8 + i * 4.18
    card(slide, x, 1.7, 3.75, 3.8, head, body, accent, heading_size=17, body_size=14)
text(slide, 1.0, 5.95, 11.3, 0.45,
     "Do not ask visitors for names, contact details, real accounts or personal stories.",
     16, NAVY, True, PP_ALIGN.CENTER)

# 24 — 60 second volunteer timer
slide = title_slide("Volunteer practice • the 60-second visitor target", "Volunteer training")
shape(slide, 0.9, 1.6, 3.0, 3.4, NAVY)
text(slide, 1.1, 2.12, 2.6, 0.5, "TARGET", 16, WHITE, True, PP_ALIGN.CENTER)
text(slide, 1.1, 2.9, 2.6, 0.95, "00:60", 42, YELLOW, True, PP_ALIGN.CENTER)
text(slide, 1.1, 4.15, 2.6, 0.45, "START PRACTICE", 14, WHITE, True, PP_ALIGN.CENTER)
for i, (head, body) in enumerate([
    ("CLARITY", "Could a first-time visitor follow?"),
    ("ACCURACY", "Was the safety rule correct?"),
    ("DEMO", "Did the visitor see the key clue?"),
    ("GOLDEN RULE", "Did they leave with one action?"),
]):
    y = 1.65 + i * 1.0
    card(slide, 4.65, y, 7.35, 0.78, head, body, GREEN if i == 3 else BLUE,
         heading_size=14, body_size=13)
text(slide, 1.05, 5.75, 11.15, 0.56,
     "At zero: TIME COMPLETE. Volunteers can self-rate; names and scores are not stored.",
     16, NAVY, True, PP_ALIGN.CENTER)

# 25 — FAQ one
slide = title_slide("Visitor FAQ • PINs, QR codes and screenshots")
faqs = [
    ("Can I receive money by entering my UPI PIN?",
     "No. A UPI PIN authorizes a payment."),
    ("Is every QR code dangerous?",
     "No. Check the destination and what action the page asks you to take."),
    ("Can a payment screenshot prove money arrived?",
     "No. Verify the credit in your own account."),
]
for i, (q, a) in enumerate(faqs):
    y = 1.55 + i * 1.45
    card(slide, 0.95, y, 11.35, 1.18, "Q  " + q, "A  " + a,
         [BLUE, YELLOW, GREEN][i], heading_size=15, body_size=14)

# 26 — FAQ two
slide = title_slide("Visitor FAQ • reporting and OTPs")
faqs = [
    ("What should I do after suspected cyber fraud?",
     "Contact your bank/payment provider promptly, call 1930 and report through the official portal."),
    ("Should I share an OTP with a bank employee or caller?",
     "No. Keep OTPs private. Do not read them aloud or share them in a message."),
    ("Should I open a suspicious URL to check whether it is real?",
     "No. Do not open it. Verify the sender using a trusted, independently known channel."),
]
for i, (q, a) in enumerate(faqs):
    y = 1.55 + i * 1.45
    card(slide, 0.95, y, 11.35, 1.18, "Q  " + q, "A  " + a,
         [RED, BLUE, YELLOW][i], heading_size=15, body_size=14)

# 27 — reporting steps
slide = title_slide("If fraud happens • act quickly and preserve evidence", "Reporting & help")
steps = [
    ("1", "STOP", "Do not send more money."),
    ("2", "CONTACT", "Call your bank/payment provider promptly."),
    ("3", "CALL 1930", "Use the national cyber-fraud helpline."),
    ("4", "REPORT", "cybercrime.gov.in"),
    ("5", "PRESERVE", "Screenshots, messages, chats, phone numbers, URLs, transaction IDs, dates and times."),
]
for i, (number, head, body) in enumerate(steps):
    y = 1.43 + i * 0.9
    shape(slide, 0.95, y, 0.58, 0.58, RED if i == 2 else BLUE)
    text(slide, 1.02, y + 0.08, 0.44, 0.38, number, 16, WHITE, True, PP_ALIGN.CENTER)
    text(slide, 1.8, y + 0.05, 2.0, 0.4, head, 16, RED if i == 2 else NAVY, True)
    text(slide, 3.95, y + 0.02, 7.95, 0.52, body, 15, INK)
text(slide, 1.0, 6.15, 11.3, 0.5,
     "Official reporting site: https://cybercrime.gov.in/", 17, BLUE, True, PP_ALIGN.CENTER)

# 28 — print materials and posters
slide = title_slide("Exhibition materials • ready to generate and print", "Materials")
poster_samples = [
    ("stop-think-verify-A4.png", "STOP • THINK • VERIFY"),
    ("qr-upi-pin-A4.png", "QR + UPI PIN = PAYMENT"),
    ("screenshot-not-payment-A4.png", "SCREENSHOT ≠ PAYMENT"),
]
for i, (filename, caption) in enumerate(poster_samples):
    x = 1.0 + i * 3.15
    image(slide, POSTER_DIR / filename, x, 1.42, 2.25, 3.18)
    text(slide, x - 0.1, 4.68, 2.45, 0.42, caption, 12, NAVY, True, PP_ALIGN.CENTER)
card(slide, 10.25, 1.55, 2.35, 3.55, "GENERATED SET",
     "8 poster designs\nA4 + A3 sizes\n10 phishing cards\nAnswer sheet\n6 payment images\nJunior script cards\nVisitor materials",
     BLUE, heading_size=14, body_size=13)
text(slide, 1.0, 5.65, 11.2, 0.55,
     "The site’s Materials page generates files locally; PDFs and posters can be printed before the event.",
     15, MUTED, align=PP_ALIGN.CENTER)

# 29 — materials/manual safety/print details
slide = title_slide("Materials checklist • prepare before opening the exhibition", "Materials")
columns = [
    ("PRINT", "A4/A3 awareness posters\nPhishing cards + separate answer sheet\nManual and volunteer script cards"),
    ("DIGITAL", "Laptop + charger\nProjector / display\nLive website and station QR slides"),
    ("TEST", "Open each page\nScan QR destinations\nCheck image/PDF output\nVerify sound is not required"),
]
for i, (head, body) in enumerate(columns):
    card(slide, 0.85 + i * 4.12, 1.7, 3.7, 3.1, head, body,
         [BLUE, YELLOW, GREEN][i], heading_size=18, body_size=16)
text(slide, 1.0, 5.55, 11.1, 0.58,
     "Print-friendly pages hide navigation and retain readable text and page breaks.",
     17, NAVY, True, PP_ALIGN.CENTER)

# 30 — offline and hosted access
slide = title_slide("Hosted online for visitors • local mode for offline demonstrations")
card(slide, 0.9, 1.65, 5.45, 3.1, "PUBLIC RENDER SITE",
     BASE_URL + "\n\nVisitors scan the HTTPS QR codes using internet access. Render may take a little time to wake if idle.",
     BLUE, heading_size=17, body_size=16)
card(slide, 6.95, 1.65, 5.45, 3.1, "LOCAL EXHIBITION LAPTOP",
     "Run the Flask app at http://127.0.0.1:5000.\n\nThe demos and material generation can run locally without internet. A phone cannot use 127.0.0.1 to reach the laptop.",
     GREEN, heading_size=17, body_size=15)
text(slide, 1.0, 5.45, 11.2, 0.62,
     "Choose the hosted QR codes for public visitors; use local mode only for a laptop-based offline demo.",
     16, NAVY, True, PP_ALIGN.CENTER)

# 31 — complete project path
slide = title_slide("From message to safer decision • the visitor learning path")
journey = [
    ("NOTICE", "A message, QR, request or screenshot"),
    ("PAUSE", "Urgency does not require instant action"),
    ("CHECK", "Sender • link • destination • request"),
    ("VERIFY", "Use a trusted channel or your own account"),
    ("REPORT", "Call 1930 and preserve evidence if needed"),
]
for i, (head, body) in enumerate(journey):
    x = 0.55 + i * 2.57
    shape(slide, x, 2.15, 2.18, 2.25, [BLUE, YELLOW, BLUE, GREEN, RED][i])
    text(slide, x + 0.12, 2.52, 1.94, 0.42, head, 17, WHITE, True, PP_ALIGN.CENTER)
    text(slide, x + 0.19, 3.18, 1.8, 0.85, body, 14, WHITE, align=PP_ALIGN.CENTER)
    if i < 4:
        text(slide, x + 2.21, 2.96, 0.34, 0.44, "›", 28, NAVY, True, PP_ALIGN.CENTER)
text(slide, 1.0, 5.25, 11.25, 0.62,
     "CLICK turns abstract advice into a small action visitors can practise and remember.",
     19, NAVY, True, PP_ALIGN.CENTER)

# 32 — final takeaways
slide = title_slide("The four golden rules", "Take these home")
rules = [
    ("STOP", "Do not act under pressure.", RED),
    ("THINK", "Ask what the message or request is asking you to do.", YELLOW),
    ("VERIFY", "Check via a trusted route; inspect QR/link destinations.", BLUE),
    ("PROTECT", "Keep OTPs and PINs secret; verify payment in your own account.", GREEN),
]
for i, (head, body, accent) in enumerate(rules):
    y = 1.5 + i * 1.12
    shape(slide, 1.0, y, 2.3, 0.76, accent)
    text(slide, 1.1, y + 0.17, 2.1, 0.4, head, 18, WHITE, True, PP_ALIGN.CENTER)
    text(slide, 3.75, y + 0.12, 7.8, 0.5, body, 18, INK, True)
text(slide, 1.0, 6.12, 11.2, 0.48,
     "STOP  •  THINK  •  VERIFY", 24, NAVY, True, PP_ALIGN.CENTER)

# 33–35 — YouTube video resources
video_resources = [
    (
        "UPI FRAUD AWARENESS AV",
        "https://youtu.be/UasqK0JA6co?si=cxHeFuLaT1fSu9Aq",
        "UPI FRAUD",
        "Use alongside the UPI station. Reinforce the habit of checking requests and verifying payment in your own account.",
        RED,
    ),
    (
        "HOW PHISHING WORKS IN REAL LIFE",
        "https://youtu.be/gSQgbCo6PAg?si=q_6x5UmAx96WmQfp",
        "PHISHING",
        "After viewing, ask: what made the message convincing, and what could the person have checked before acting?",
        BLUE,
    ),
    (
        "QR CODE AWARENESS: FAKE CODES AND HOW TO AVOID THEM",
        "https://youtu.be/eWrsleFn9mo?si=UETAddKNO02Gmkki",
        "QR SECURITY",
        "Use with the QR station. Discuss destination previews and checking for unexpected replacement stickers.",
        GREEN,
    ),
]

for index, (heading, url, category, discussion, accent) in enumerate(video_resources, 1):
    slide = title_slide("Watch & discuss • " + category.title(), "Video resource " + str(index))
    shape(slide, 0.9, 1.55, 7.15, 3.9, PALE)
    text(slide, 1.25, 1.88, 6.45, 0.34, category, 13, accent, True)
    text(slide, 1.25, 2.45, 6.3, 0.92, heading, 23, NAVY, True)
    text(slide, 1.25, 3.6, 6.3, 1.0, discussion, 17, INK, valign=MSO_ANCHOR.TOP)
    play_button = shape(slide, 1.25, 4.82, 2.65, 0.5, RED)
    play_button.click_action.hyperlink.address = url
    play_label = text(slide, 1.38, 4.89, 2.4, 0.32, "▶  PLAY VIDEO ON YOUTUBE", 12, WHITE, True, PP_ALIGN.CENTER)
    play_label.click_action.hyperlink.address = url
    qr = image(slide, make_external_qr("youtube-video-" + str(index), url), 8.75, 1.8, 2.35, 2.35)
    qr.click_action.hyperlink.address = url
    text(slide, 8.28, 4.25, 3.3, 0.42, "SCAN TO OPEN VIDEO", 14, BLUE, True, PP_ALIGN.CENTER)
    text(slide, 8.12, 4.78, 3.65, 0.55, "Internet required. Opens YouTube in a browser; the video is not embedded in this deck.", 11, MUTED, align=PP_ALIGN.CENTER)
    text(slide, 1.0, 5.85, 11.1, 0.55,
         "Facilitator tip: play the clip, then ask visitors to name one safe action they would take.",
         16, NAVY, True, PP_ALIGN.CENTER)

# 36 — closing with live site links and QR
slide = prs.slides.add_slide(BLANK)
slide.background.fill.solid()
slide.background.fill.fore_color.rgb = NAVY
shape(slide, 0, 0, 13.333, 0.2, YELLOW, False)
text(slide, 0.9, 0.75, 7.1, 0.75, "Thank you", 42, WHITE, True)
text(slide, 0.95, 1.85, 7.0, 0.62, "STOP  •  THINK  •  VERIFY", 25, YELLOW, True)
text(slide, 0.95, 2.75, 7.0, 0.55, "MEA ENGINEERING COLLEGE", 19, WHITE, True)
text(slide, 0.95, 3.65, 7.3, 0.7,
     "Explore the live demo, try a station, and share one safety rule with someone else.",
     19, WHITE)
text(slide, 0.95, 5.42, 7.6, 0.38, BASE_URL, 15, WHITE, True)
text(slide, 8.95, 2.05, 3.3, 0.9, "Homepage QR\non slide 1", 20, WHITE, True, PP_ALIGN.CENTER)
text(slide, 0.95, 6.72, 11.3, 0.28,
     "EDUCATIONAL DEMONSTRATION • NO REAL BANKING DATA • NO REAL CREDENTIALS",
     10, WHITE, True, PP_ALIGN.CENTER)

for obsolete in (
    "home.png", "live-closing.png", "materials.png", "phishing-training.png",
    "phishing.png", "qr-security.png", "reporting.png", "upi.png", "volunteer.png",
):
    obsolete_path = QR_DIR / obsolete
    if obsolete_path.exists():
        obsolete_path.unlink()

prs.save(OUT)
print("Saved:", OUT)
print("Slides:", len(prs.slides))
print("Live QR codes:", len(list(QR_DIR.glob("*.png"))))
