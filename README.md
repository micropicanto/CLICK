# CLICK · Cyber Fraud Exhibition

MEA Engineering College · CLICK District Conclave 2026

## Replace the original project

Extract the new ZIP into a temporary folder. Inside the extracted CLICK-main folder you will see index.html, app.py, assets, routes, generated and the slideshow together. Copy the **contents of this folder** into the root of your existing exhibition repository and allow matching files to be replaced. Keep your existing .git directory. Avoid putting a second CLICK-main folder inside the repository. The original downloaded ZIP is unchanged.

## Open the exhibition

For the simplest offline setup, double-click **index.html**, choose **Fullscreen**, then **Start the three-station tour**. No server, installation, phone, camera or payment app is required. Use a recent desktop browser. Use Tab, Shift+Tab, Enter or Space to operate controls. Smaller displays scroll vertically. The footer retains the college name.

| Station | What the audience sees | What to ask |
| --- | --- | --- |
| Phishing detection | Instagram, Facebook and email learning scenarios with fictional services. Use a keyboard to practise the fixed words demo and password or choose Fill demo details. | “Which site would get your password?” Reveal the numbered warning signs and the safe next step. |
| QR code fraud | First preview the ₹80 canteen code. Swap the sticker and preview again. The payee changes from MEA Canteen to North Desk. A second example changes the address on an event poster. | “Why did the payee change when the amount stayed the same?” Confirm unexpected details with the cashier or organizer. |
| UPI and fake payments | Compare a buyer’s ₹1,250 receipt with the seller’s own activity. Try a refund collect request or a buyer asking for a PIN. | “What evidence on your own device would confirm the credit?” Let visitors choose both outcomes. |

Each station has a presenter cue, repeatable examples and a next-station button. Finish the tour to show the three takeaways and restart for the next group. The Presenter page links the attack lifecycle, prevention and reporting guides. The original ten-message quiz is available from Stations. Materials includes 26 original downloads across slides, posters, cards and handouts.

## Keep using Flask or Render

The original Flask app and its supporting files are included. The home page and the existing /phishing, /qr-security and /upi addresses now serve the integrated exhibition. The original quiz, QR phone-scan page and UPI gallery remain at /phishing/quiz, /qr-security/scan and /upi/gallery. Original /materials, /training, /report and /qr-demo pages remain available. Materials in the Flask edition includes a full ZIP download and printable QR codes pointing to the current host.

To run locally from PowerShell in the project root:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Visit http://127.0.0.1:5000. For Render, use the existing Python service, install with `pip install -r requirements.txt` and start with `gunicorn app:app`. Keep the existing secret in the host settings. Do not commit secrets or virtual environments. No public site is updated by extracting these files.

## Static hosting

Vercel can serve the offline edition. Import the repository, choose the root containing vercel.json and select the Other framework preset. The configuration runs `node tools/build-static.cjs` and serves `dist`. This copies only the exhibition assets and downloads. It does not deploy the Python app. The three stations, challenges and individual downloads work without Flask. Server-generated print ZIPs and current-host QR endpoints are Flask features.

The archived PowerPoint contains links from the original deployment. Check these before projecting the slides at a different venue or host. For phone-free presentations use the guided tour, whose QR images encode plain educational text.

## Safety and teaching notes

No simulated action opens a suspicious link, requests a camera, performs a transaction, or submits data. The guided username and password controls only display prefixes of fixed demo words and a mask. There is no free-form typing, paste, PIN or OTP field. Scenario choices and scores are held only in page memory. The frontend has no analytics, browser storage or external runtime dependencies. Opening the reporting portal is a deliberate external navigation. Hosting platforms may keep their own access logs.

The QR preview illustrates what to inspect before continuing. An automatically decoded text label is not bank verification. In a real UPI payment app, read the beneficiary and amount on the confirmation screen and independently confirm an unexpected name. [NPCI fraud awareness](https://www.npci.org.in/fraud-awareness) and [NPCI beneficiary-name guidance](https://www.npci.org.in/uploads/UPI_OC_No_101_A_FY_2025_26_Strengthening_beneficiary_name_verification_and_display_during_UPI_transactions_eb7bd7ed72.pdf) support the QR and UPI lessons. [India’s official cybercrime portal](https://cybercrime.gov.in/) provides incident reporting.

## Verified before packaging

- All nine original Flask tests passed on a scratch copy, including original routes, generators, material downloads and invalid paths. The archived print materials were preserved.
- Playwright in Chrome 158 tested the guided tour at 320×568, 390×844, 1366×768, 1920×1080 and 3840×2160. The tests checked both new QR examples, all three UPI examples, safe and risky choices, reveals, resets, station transitions and all three fictional phishing screens. No horizontal page overflow was observed.
- Checked guided keyboard input, password masking, blocked sign-in, numbered clues, fullscreen navigation, ten quiz answers, score and replay. All 26 resource links returned their files from Flask.
- Completed the tour directly from index.html with networking disabled. Browser checks reported no unexpected requests or console errors.
- Decoded all four new QR PNGs and verified that they contain educational plain text. They do not encode payment instructions or a live URL.
- Ran the static build and checked the configured Vercel properties against the published schema. No public deployment, physical TV or physical phone camera was tested.

README-original.md is the archived project documentation. Use this README for the integrated edition.
