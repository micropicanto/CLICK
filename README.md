# CLICK Cyber Fraud Detection & Prevention Exhibition

## Project purpose
An offline educational exhibition for MEA Engineering College on phishing detection, QR-code safety, UPI fraud and fake payment identification.

## Features
- Three interactive exhibition stations
- Safe fictional phishing and QR training simulations
- UPI PIN and fake-payment demonstrations
- Junior volunteer timer and scripts
- Reporting guidance
- Local QR, poster, card and PDF generation

## Technology
Python 3.11+, Flask, SQLite, HTML5, CSS3, vanilla JavaScript, ReportLab, Pillow and qrcode.

## Windows installation
```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000

## Generate materials
Open `/materials` and select **GENERATE ALL MATERIALS**, or run:
```powershell
python -c "from tools.generate_all import generate_all; print('\n'.join(generate_all()))"
```

## Print materials
Open generated PNG or PDF files in the Windows print viewer. Generated PDFs and posters are in `generated/pdf` and `generated/posters`.

## Pages
`/`, `/phishing`, `/phishing-training`, `/qr-security`, `/qr-demo/safe`, `/qr-demo/training`, `/upi`, `/training`, `/report`, `/materials`

## Exhibition setup
1. Use a laptop with Python and the virtual environment installed.
2. Start the app and open the local URL.
3. Put the browser in full-screen or kiosk view.
4. Generate and test all materials before the event.
5. Keep this app off public networks.

## Safety
The app does not transmit credentials, OTPs, PINs or banking data and does not perform transactions.

## Troubleshooting
- If a module is missing, activate the virtual environment and run `pip install -r requirements.txt`.
- If a QR or PDF is missing, open `/materials` and generate all materials.
- If port 5000 is busy, stop the existing process or change the port in `app.py`.
