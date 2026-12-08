# CLICK Cyber Fraud Detection & Prevention Exhibition

An educational cyber-fraud awareness exhibition for MEA Engineering College covering phishing, QR-code safety, UPI fraud, fake-payment messages and cybercrime reporting.

## Live website

The latest version is hosted on Render:

**https://click-j5xn.onrender.com**

The hosted version generates QR codes that point back to the deployed site.

## Latest updates

- Added `CLICK_Exhibition_Slideshow_Final.pptx`, the final exhibition presentation.
- Added presentation-ready QR images for the live website and safe/training demonstration pages.
- Added live-site QR support for the hosted Render deployment.
- Updated the exhibition setup with hosted and local access paths.

## Features

- Interactive phishing detection and training
- Safe QR security demonstrations
- UPI PIN and fake-payment training
- Junior volunteer scripts
- Cybercrime reporting guidance
- Automatic QR, poster, card and PDF generation
- Exhibition-safe simulations that collect no real credentials or payment data

## Technology

Python 3.11+, Flask, Gunicorn, SQLite, HTML5, CSS3, vanilla JavaScript, ReportLab, Pillow and qrcode.

## Public Render deployment

Render uses the repository's `Procfile`:

```text
web: gunicorn app:app
```

Recommended Render settings:

- **Runtime:** Python
- **Build command:** `pip install -r requirements.txt`
- **Start command:** `gunicorn app:app`
- **Environment variable:** `CLICK_SECRET_KEY=<a strong private secret>`

Render provides the required `PORT` environment variable automatically. The application also supports SQLite with the local `data/click.db` database.

## Local Windows installation

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open **http://127.0.0.1:5000** locally.

## Running with Gunicorn

```powershell
gunicorn app:app
```

## Generate exhibition materials

Open `/materials` on the live or local site and select **GENERATE ALL MATERIALS**, or run:

```powershell
python -c "from tools.generate_all import generate_all; print('\n'.join(generate_all()))"
```

## Print materials

Generated PDFs are stored in `generated/pdf`, posters in `generated/posters`, payment cards in `generated/cards`, and QR images in `generated/qr`. The final slideshow is available at `CLICK_Exhibition_Slideshow_Final.pptx`.

## Website pages

| Page | Purpose |
| --- | --- |
| `/` | Exhibition home |
| `/phishing` | Phishing detection examples |
| `/phishing-training` | Phishing training |
| `/qr-security` | QR safety station |
| `/qr-demo/safe` | Safe QR demonstration |
| `/qr-demo/training` | Training QR page |
| `/upi` | UPI PIN and fake-payment training |
| `/training` | Volunteer scripts |
| `/report` | Reporting and help |
| `/materials` | Generate exhibition materials |

## Exhibition setup

1. Open the [live Render site](https://click-j5xn.onrender.com) or start the app locally.
2. Generate and test all materials before the event.
3. Put the browser in full-screen or kiosk view.
4. Use fictional examples only; do not enter real OTPs or PINs.
5. Show the official reporting guidance for real incidents.

## Safety

The app does not transmit or store credentials, OTPs, PINs or banking data and does not perform transactions. It is for educational simulation and awareness only.

## Troubleshooting

- If a module is missing, activate the virtual environment and run `pip install -r requirements.txt`.
- If a QR or PDF is missing, open `/materials` and generate all materials.
- If port 5000 is busy, stop the existing process or change `PORT` before starting `app.py`.
- Render should be set to run `gunicorn app:app`; do not use Flask's debug server for hosted deployment.

## Updated resources and verification
The Resources page now downloads bundled print materials directly. Download All creates a ZIP with current-site QR codes in memory; it does not regenerate posters or PDFs on public requests. Volunteer scripts and reporting guidance remain accessible as web pages. On local loopback, QR codes work only on the hosting device; use the public HTTPS deployment for visitor phones.

Run `python -m pytest -q` after installing requirements and pytest. Manually test each quiz answer and restart, QR reset, UPI approve/decline in both orders, all tabs, screenshot choices, fullscreen and every resource download. Runtime and browser tests were not executed in the editing environment because Flask could not be installed.
