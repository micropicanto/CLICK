'use strict';
const quizItems=[
  {"id":1,"sender":"support@demo-kyc.example","subject":"KYC update required","message":"Your demo account will be blocked in 24 hours. Update your KYC now.","url":"https://demo-kyc.example/update","safe":false,"red_flags":["Urgent language","Suspicious domain","Threatening language"],"explanation":"Urgency and a threat are used to make you act without checking."},
  {"id":2,"sender":"Demo Lottery Team","subject":"You won a prize","message":"Congratulations! Pay a small demo fee to claim your prize.","url":"https://claim-demo.example","safe":false,"red_flags":["Unexpected prize","Generic greeting","Unexpected link"],"explanation":"Unexpected prizes often ask for fees or personal information."},
  {"id":3,"sender":"parcel-alert@demo.example","subject":"Parcel needs address confirmation","message":"Your parcel is held. Confirm the address using this link.","url":"https://parcel-demo.example/confirm","safe":false,"red_flags":["Suspicious sender","Unexpected link","Urgent language"],"explanation":"Unexpected delivery alerts can lead to fake payment or login pages."},
  {"id":4,"sender":"jobs@trustedcareers.example","subject":"Welcome to the interview process","message":"The Human Resources team invites you to a scheduled campus interview.","url":"","safe":true,"red_flags":[],"explanation":"This example does not contain an urgent demand or suspicious request."},
  {"id":5,"sender":"security@social-demo.example","subject":"Suspicious sign-in detected","message":"We detected a sign-in. Enter your password and OTP to verify it.","url":"https://verify-demo.example","safe":false,"red_flags":["OTP request","Unexpected login","Suspicious domain"],"explanation":"Legitimate services do not need you to share an OTP through a message."},
  {"id":6,"sender":"refund-desk@demo.example","subject":"Refund pending","message":"A refund of ₹4,999 is waiting. Share your UPI PIN to receive it.","url":"","safe":false,"red_flags":["PIN request","Unusual refund demand"],"explanation":"A UPI PIN is used to authorize payment, never to receive money."},
  {"id":7,"sender":"Account Notice","subject":"Account suspension","message":"Your account may close today unless you reply with your username and password.","url":"","safe":false,"red_flags":["Threatening language","Password request","Generic greeting"],"explanation":"A real service will not ask for passwords by reply or urgent message."},
  {"id":8,"sender":"care@demo-support.example","subject":"Urgent service request","message":"Call this number immediately or lose your service.","url":"tel:+910000000000","safe":false,"red_flags":["Urgent language","Unexpected link","Suspicious sender"],"explanation":"Unknown customer-care messages may be attempts to impersonate a service."},
  {"id":9,"sender":"gov-update@demo.example","subject":"Important government-style notice","message":"Complete this urgent form or face a penalty.","url":"https://gov-document-demo.example","safe":false,"red_flags":["Threatening language","Suspicious domain","Urgent language"],"explanation":"Check notices through official, independently known government websites."},
  {"id":10,"sender":"College Library","subject":"Library reminder","message":"Your library book is due next Friday. Renew it in the college portal.","url":"","safe":true,"red_flags":[],"explanation":"This routine reminder is not asking for payment or credentials."}
];
const materials=[
  [
    "Presentation",
    "Original exhibition slide deck.",
    [
      [
        "Exhibition slideshow",
        "CLICK_Exhibition_Slideshow_Final.pptx"
      ]
    ]
  ],
  [
    "Volunteer handouts",
    "Print the quiz and keep the answer sheet with the presenter.",
    [
      [
        "CLICK Cyber Fraud Exhibition Manual",
        "generated/pdf/CLICK_Cyber_Fraud_Exhibition_Manual.pdf"
      ],
      [
        "Phishing Cards",
        "generated/pdf/Phishing_Cards.pdf"
      ],
      [
        "Phishing Cards Answer Sheet",
        "generated/pdf/Phishing_Cards_Answer_Sheet.pdf"
      ]
    ]
  ],
  [
    "Posters",
    "Choose the A3 or A4 version for your display.",
    [
      [
        "check before click A3",
        "generated/posters/check-before-click-A3.png"
      ],
      [
        "check before click A4",
        "generated/posters/check-before-click-A4.png"
      ],
      [
        "click mea A3",
        "generated/posters/click-mea-A3.png"
      ],
      [
        "click mea A4",
        "generated/posters/click-mea-A4.png"
      ],
      [
        "cyber fraud call 1930 A3",
        "generated/posters/cyber-fraud-call-1930-A3.png"
      ],
      [
        "cyber fraud call 1930 A4",
        "generated/posters/cyber-fraud-call-1930-A4.png"
      ],
      [
        "dont trust urgency A3",
        "generated/posters/dont-trust-urgency-A3.png"
      ],
      [
        "dont trust urgency A4",
        "generated/posters/dont-trust-urgency-A4.png"
      ],
      [
        "never share otp pin A3",
        "generated/posters/never-share-otp-pin-A3.png"
      ],
      [
        "never share otp pin A4",
        "generated/posters/never-share-otp-pin-A4.png"
      ],
      [
        "qr upi pin A3",
        "generated/posters/qr-upi-pin-A3.png"
      ],
      [
        "qr upi pin A4",
        "generated/posters/qr-upi-pin-A4.png"
      ],
      [
        "screenshot not payment A3",
        "generated/posters/screenshot-not-payment-A3.png"
      ],
      [
        "screenshot not payment A4",
        "generated/posters/screenshot-not-payment-A4.png"
      ],
      [
        "stop think verify A3",
        "generated/posters/stop-think-verify-A3.png"
      ],
      [
        "stop think verify A4",
        "generated/posters/stop-think-verify-A4.png"
      ]
    ]
  ],
  [
    "Payment cards",
    "Six fictional receipts for the UPI station.",
    [
      [
        "payment training 1",
        "generated/cards/payment-training-1.png"
      ],
      [
        "payment training 2",
        "generated/cards/payment-training-2.png"
      ],
      [
        "payment training 3",
        "generated/cards/payment-training-3.png"
      ],
      [
        "payment training 4",
        "generated/cards/payment-training-4.png"
      ],
      [
        "payment training 5",
        "generated/cards/payment-training-5.png"
      ],
      [
        "payment training 6",
        "generated/cards/payment-training-6.png"
      ]
    ]
  ]
];
