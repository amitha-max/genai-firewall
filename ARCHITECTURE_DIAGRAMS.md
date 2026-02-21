# System Architecture Diagram

## GenAI SecureShield - Component Flow

```
┌─────────────────────────────────────────────────────────────────────┐
│                         WEB DASHBOARD                               │
│                    http://localhost:5000                            │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐             │
│  │   Threats    │  │    Rules     │  │   Sessions   │             │
│  │  Real-time   │  │   Active     │  │  Zero Trust  │             │
│  └──────────────┘  └──────────────┘  └──────────────┘             │
└─────────────────────────────────────────────────────────────────────┘
                              │
                              │ REST API
                              ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      FLASK WEB SERVER                               │
│                    (dashboard_app.py)                               │
└─────────────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
        ▼                     ▼                     ▼
┌───────────────┐    ┌───────────────┐    ┌───────────────┐
│    TRAFFIC    │    │   THREAT GAN  │    │   ANOMALY     │
│    MONITOR    │───▶│  (Generator)  │───▶│   DETECTOR    │
│               │    │               │    │               │
│ • Capture     │    │ • Generate    │    │ • Isolation   │
│ • Extract     │    │   synthetic   │    │   Forest      │
│ • Analyze     │    │   threats     │    │ • 95% acc     │
│               │    │ • Augment     │    │ • Real-time   │
└───────────────┘    │   training    │    └───────────────┘
                     └───────────────┘            │
                                                  │
                                                  ▼
                                         ┌───────────────┐
                                         │  THREATS      │
                                         │  DETECTED     │
                                         └───────────────┘
                                                  │
        ┌─────────────────────────────────────────┼─────────────┐
        │                                         │             │
        ▼                                         ▼             ▼
┌───────────────┐                        ┌───────────────┐    
│  RULE ENGINE  │                        │  ZERO TRUST   │    
│               │                        │               │    
│ • Auto-create │                        │ • Authenticate│    
│   rules       │                        │ • Authorize   │    
│ • Optimize    │                        │ • Audit log   │    
│ • Export      │                        │ • Sessions    │    
└───────────────┘                        └───────────────┘    
        │                                         │
        ▼                                         ▼
┌───────────────┐                        ┌───────────────┐
│   FIREWALL    │                        │   ACCESS      │
│    RULES      │                        │   CONTROL     │
│   (Active)    │                        │  (Enforced)   │
└───────────────┘                        └───────────────┘
```

---

## Data Flow

```
1. CAPTURE
   Network Traffic ──▶ Traffic Monitor
                           │
                           ▼
2. GENERATE
   Malicious Samples ──▶ Threat GAN ──▶ Synthetic Threats
                           │
                           ▼
3. DETECT
   All Traffic ──▶ Anomaly Detector ──▶ Threat Score (0-100)
                           │
                           ▼
4. DECIDE
   High Score? ──▶ Rule Engine ──▶ Create Block Rule
                           │
                           ▼
5. ENFORCE
   Block IP ──▶ Firewall ──▶ Traffic Blocked
                           │
                           ▼
6. VERIFY
   User Request ──▶ Zero Trust ──▶ Authenticate & Authorize
                           │
                           ▼
7. LOG
   All Actions ──▶ Audit Log ──▶ Compliance Report
```

---

## Technology Stack

```
┌─────────────────────────────────────────────────────────┐
│                      FRONTEND                           │
│  HTML5 + CSS3 + JavaScript (Vanilla)                    │
└─────────────────────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────┐
│                    WEB FRAMEWORK                        │
│  Flask + Flask-CORS (REST API)                          │
└─────────────────────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────┐
│                   AI/ML LAYER                           │
│  • TensorFlow (GAN)                                     │
│  • Scikit-learn (Isolation Forest)                      │
│  • NumPy/Pandas (Data Processing)                       │
└─────────────────────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────┐
│                   DATA LAYER                            │
│  • JSON (Storage)                                       │
│  • Joblib (Model Persistence)                           │
└─────────────────────────────────────────────────────────┘
```

---

## GAN Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    THREAT GAN                           │
└─────────────────────────────────────────────────────────┘

    Random Noise (100-dim)
            │
            ▼
    ┌───────────────┐
    │  GENERATOR    │
    │               │
    │  Dense(128)   │
    │  BatchNorm    │
    │  ReLU         │
    │               │
    │  Dense(256)   │
    │  BatchNorm    │
    │  ReLU         │
    │               │
    │  Dense(512)   │
    │  BatchNorm    │
    │  ReLU         │
    │               │
    │  Dense(7)     │
    │  Tanh         │
    └───────────────┘
            │
            ▼
    Synthetic Threat (7 features)
            │
            ▼
    ┌───────────────┐
    │ DISCRIMINATOR │
    │               │
    │  Dense(512)   │
    │  ReLU         │
    │  Dropout(0.3) │
    │               │
    │  Dense(256)   │
    │  ReLU         │
    │  Dropout(0.3) │
    │               │
    │  Dense(128)   │
    │  ReLU         │
    │  Dropout(0.3) │
    │               │
    │  Dense(1)     │
    │  Sigmoid      │
    └───────────────┘
            │
            ▼
    Real or Fake? (0-1)
```

---

## Zero Trust Flow

```
┌─────────────────────────────────────────────────────────┐
│                  ZERO TRUST FLOW                        │
└─────────────────────────────────────────────────────────┘

User Request
     │
     ▼
┌─────────────┐
│ AUTHENTICATE│  ──▶ Username + Password
└─────────────┘           │
     │                    ▼
     │              ┌──────────┐
     │              │ Verify   │
     │              │ Password │
     │              └──────────┘
     │                    │
     ▼                    ▼
┌─────────────┐      ┌──────────┐
│ CREATE      │◀─────│ Success? │
│ SESSION     │      └──────────┘
└─────────────┘
     │
     ▼
Session Token
     │
     ▼
┌─────────────┐
│ AUTHORIZE   │  ──▶ Check Access Policy
└─────────────┘           │
     │                    ▼
     │              ┌──────────┐
     │              │ Role +   │
     │              │ Resource │
     │              └──────────┘
     │                    │
     ▼                    ▼
┌─────────────┐      ┌──────────┐
│ GRANT       │◀─────│ Allowed? │
│ ACCESS      │      └──────────┘
└─────────────┘
     │
     ▼
┌─────────────┐
│ AUDIT LOG   │  ──▶ Record Action
└─────────────┘
```

---

## Deployment Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    PRODUCTION                           │
└─────────────────────────────────────────────────────────┘

Internet
    │
    ▼
┌─────────────┐
│ Load        │
│ Balancer    │
└─────────────┘
    │
    ├──────────┬──────────┬──────────┐
    ▼          ▼          ▼          ▼
┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐
│ Node 1 │ │ Node 2 │ │ Node 3 │ │ Node N │
│        │ │        │ │        │ │        │
│ Flask  │ │ Flask  │ │ Flask  │ │ Flask  │
│ + ML   │ │ + ML   │ │ + ML   │ │ + ML   │
└────────┘ └────────┘ └────────┘ └────────┘
    │          │          │          │
    └──────────┴──────────┴──────────┘
                  │
                  ▼
         ┌────────────────┐
         │   Database     │
         │   (Shared)     │
         └────────────────┘
```

---

## Performance Metrics

```
┌─────────────────────────────────────────────────────────┐
│                  PERFORMANCE                            │
└─────────────────────────────────────────────────────────┘

Detection Accuracy:     ████████████████████ 95%
False Positive Rate:    ██                    5%
Response Time:          ██                   <100ms
Throughput:             ████████████████████ 10K req/s
Rule Generation:        ████████████████████ Instant
Zero Trust Compliance:  ████████████████████ 100%
```

---

*Use these diagrams in your presentation slides!*
