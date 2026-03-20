# 🎯 SaaS Sales Cycle Simulator

[![Streamlit](https://img.shields.io/badge/Built%20with-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://python.org)
[![Sales Methodology](https://img.shields.io/badge/Methodology-MEDDPICC%20%7C%20Challenger%20%7C%20SPIN-blue)](https://en.wikipedia.org/wiki/MEDDPICC)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)

An interactive simulation that walks you through a full enterprise SaaS sales cycle — from first discovery call to signed contract. Make strategic decisions at each stage and receive real-time scoring grounded in proven sales methodologies.

**No AI/LLM calls.** All scoring is deterministic, based on a curated decision tree built from 15+ years of enterprise media sales experience.

---

## How It Works

Choose one of three realistic enterprise scenarios, then navigate five stages of the sales cycle. At each stage you face 3-4 decision points with multiple options ranked by effectiveness. Every decision is scored and explained using MEDDPICC, Challenger Sale, and SPIN Selling methodology.

```mermaid
flowchart LR
    A["🔍 Discovery\n4 decisions"] --> B["📊 Demo\n3 decisions"]
    B --> C["🧪 POC\n3 decisions"]
    C --> D["🤝 Negotiation\n3 decisions"]
    D --> E["✅ Close\n3 decisions"]
    E --> F["📊 Scorecard\n+ Advice"]

    style A fill:#e3f2fd,stroke:#1565c0
    style B fill:#e3f2fd,stroke:#1565c0
    style C fill:#e3f2fd,stroke:#1565c0
    style D fill:#e3f2fd,stroke:#1565c0
    style E fill:#e3f2fd,stroke:#1565c0
    style F fill:#c8e6c9,stroke:#2e7d32
```

---

## Scenarios

| # | Scenario | Prospect | Deal Size | Key Challenge |
|---|----------|----------|-----------|---------------|
| 1 | **Enterprise SaaS → Media Company** | Meridian Media Group ($1.2B broadcaster) | $450K/yr | Unifying audience data across linear TV and streaming |
| 2 | **AI Platform → Sports Organization** | Pinnacle Sports Group ($800M franchise) | $600K/yr | Smart-arena fan engagement + player analytics |
| 3 | **AdTech → Agency Holding Company** | Nexus Media Partners ($3.2B agency) | $1.2M/yr | Scaling programmatic to 50% of $12B media spend |

Each scenario includes a complete stakeholder map (champion, economic buyer, technical evaluator, and blocker) with distinct personalities and priorities.

---

## Scoring Dimensions

Every decision maps to one of five competency dimensions tracked throughout the simulation:

| Dimension | Weight | What It Measures |
|-----------|--------|------------------|
| Qualification Accuracy | 20% | Can you identify real deals and quantify pain? |
| Stakeholder Management | 25% | Do you multi-thread and navigate org politics? |
| Value Articulation | 20% | Can you connect product to business outcomes? |
| Objection Handling | 15% | Do you turn resistance into momentum? |
| Close Rate | 20% | Can you drive deals across the finish line? |

---

## Sample Scorecard

```
==================================================
  SALES SIMULATION SCORECARD
==================================================

  Overall Score:  78.5/100
  Grade:          A — Strong Performer
  Decisions Made: 16

--------------------------------------------------
  COMPETENCY BREAKDOWN
--------------------------------------------------
  🟢 Qualification Accuracy          87.5/100  (20% weight)
  🔵 Stakeholder Management          75.0/100  (25% weight)
  🟢 Value Articulation              91.7/100  (20% weight)
  🟡 Objection Handling              62.5/100  (15% weight)
  🔵 Close Rate                      75.0/100  (20% weight)

==================================================
```

After the scorecard, you receive personalized recommendations for each dimension — including methodology rationale, recommended reading, and specific practice exercises.

---

## Quick Start

```bash
# Clone the repository
git clone https://github.com/cjf-iii/saas-sales-simulator.git
cd saas-sales-simulator

# Install dependencies (just Streamlit)
pip install -r requirements.txt

# Launch the app
./run.sh
# or: streamlit run app.py
```

The app runs locally in your browser at `http://localhost:8501`.

---

## Project Structure

```
saas-sales-simulator/
├── app.py                  # Main Streamlit application (UI + flow control)
├── data/
│   └── scenarios.py        # 3 scenario definitions with branching decision trees
├── engine/
│   ├── scorer.py           # Deterministic scoring engine (tier → score mapping)
│   └── advisor.py          # Personalized advice generator (methodology-based)
├── requirements.txt        # Dependencies (streamlit only)
├── run.sh                  # Launch script
└── README.md
```

---

## About the Author

**CJ Fleming** — Enterprise media sales leader with 15+ years of experience driving revenue growth across digital media, advertising technology, and SaaS platforms. Columbia University AI certification. Built this simulator to demonstrate how sales methodology translates into decision frameworks that can be systematized and taught.

[LinkedIn](https://www.linkedin.com/in/cjflemingiii/) · [GitHub](https://github.com/cjf-iii)
