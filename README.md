# CareSignal

### Patient Risk Intelligence from Clinical Data

CareSignal is a full-stack healthcare intelligence prototype that transforms longitudinal synthetic patient records into explainable prioritization signals, clinical trends, executive insights, and live FDA medication intelligence.

## 🚀 Live Demo

**Live Application:**  
https://caresignal-web-five.vercel.app

**API:**  
https://caresignal-api.onrender.com

**API Documentation:**  
https://caresignal-api.onrender.com/docs

> CareSignal is an educational prototype using synthetic patient data.  
> Priority scores are demonstration-only and are not validated clinical risk scores. 

# CareSignal

**Patient Risk Intelligence from Clinical Data**

CareSignal is a full-stack healthcare intelligence prototype that transforms longitudinal synthetic patient records into explainable prioritization signals, clinical trends, executive insights, and medication intelligence enriched with live U.S. FDA data.

> **Educational prototype only. CareSignal does not provide medical diagnosis, treatment recommendations, or validated clinical risk scores.**

---

## The Problem

Healthcare systems generate large amounts of patient data, but raw records alone do not answer the most important operational questions:

* Which patients may require attention first?
* What changed in a patient's clinical history?
* Which indicators are trending in the wrong direction?
* Why was a patient prioritized?
* Can internal patient information be enriched with trusted external data?

CareSignal explores how longitudinal clinical data can be transformed into understandable and explainable decision-support signals.

---

## What CareSignal Does

CareSignal ingests synthetic patient records stored as JSON and analyzes laboratory values across multiple observations.

Instead of displaying only:

```text
Glucose: 145 mg/dL
```

CareSignal recognizes the longitudinal pattern:

```text
118 → 132 → 145
```

and surfaces:

```text
Glucose trend: RISING
```

Multiple signals are combined into a transparent demonstration priority score.

```text
Elevated latest glucose
        +
Rising glucose pattern
        +
Elevated cholesterol
        +
Multiple chronic conditions
        ↓
CareSignal Priority Score
        ↓
85 / 100 — HIGH
```

Every contributing signal is shown to the user so the result remains explainable.

---

## Product Experience

### Executive Command Center

Leadership receives a population-level view including:

* Total monitored patients
* High-priority patients
* Moderate-priority patients
* Rising glucose signals
* Rising cholesterol signals
* Prioritized patient list
* Executive summary of notable population signals

### Patient Intelligence

Selecting a patient provides:

* CareSignal priority score
* Priority classification
* Glucose trend chart
* Cholesterol trend chart
* Latest laboratory observations
* Conditions
* Medications
* Explainable score drivers
* Clinical summary
* Data provenance

### Medication Intelligence

CareSignal enriches medications using the **U.S. FDA openFDA Drug Label API**.

For supported medications, the application can display:

* Generic name
* Brand name
* Manufacturer
* Administration route
* RxCUI
* Indications and usage
* Warnings
* Adverse reactions
* Drug interactions
* Data provenance

This demonstrates how internal clinical records can be combined with an external authoritative healthcare data source.

---

## Architecture

```text
                    ┌──────────────────────┐
                    │ Synthetic EHR JSON   │
                    │ Patient Records      │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │   Pydantic Models    │
                    │ Data Validation      │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │   Patient Service    │
                    │ JSON Data Access     │
                    └──────────┬───────────┘
                               │
                   ┌───────────┴───────────┐
                   ▼                       ▼
          ┌────────────────┐      ┌────────────────┐
          │  Trend Engine  │      │ Priority Engine│
          └────────┬───────┘      └────────┬───────┘
                   │                       │
                   └───────────┬───────────┘
                               ▼
                    ┌──────────────────────┐
                    │       FastAPI        │
                    │ Intelligence APIs    │
                    └──────────┬───────────┘
                               │
                ┌──────────────┴──────────────┐
                ▼                             ▼
      ┌─────────────────┐            ┌─────────────────┐
      │ React Dashboard │            │    openFDA      │
      │ Recharts + Axios│◄───────────│ FDA Drug Labels │
      └─────────────────┘            └─────────────────┘
```

---

## Tech Stack

### Frontend

* React
* Vite
* Axios
* Recharts
* CSS

### Backend

* Python
* FastAPI
* Pydantic
* HTTPX
* python-dotenv

### Data

* Synthetic JSON patient records
* U.S. FDA openFDA Drug Label API

### Development & Deployment

* Git
* GitHub
* Render
* Vercel

---

## Main API Endpoints

### Health

```http
GET /health
```

### Patient Population

```http
GET /patients
```

### Individual Patient

```http
GET /patients/{patient_id}
```

### Patient Intelligence

```http
GET /patients/{patient_id}/intelligence
```

Returns patient information, trends, priority analysis, explanations, summary, and provenance.

### Executive Intelligence

```http
GET /executive-dashboard
```

Returns population statistics and prioritized patients.

### FDA Medication Intelligence

```http
GET /medications/{drug_name}/intelligence
```

Retrieves medication label information from openFDA.

---

## Example Patient Intelligence

```json
{
  "priorityAnalysis": {
    "score": 85,
    "level": "HIGH",
    "trends": {
      "glucose": {
        "direction": "RISING",
        "start": 118,
        "latest": 145,
        "change": 27
      }
    },
    "reasons": [
      "Latest glucose exceeds the demo monitoring threshold",
      "Glucose increased across recorded observations",
      "Multiple recorded chronic conditions"
    ]
  }
}
```

---

## Data Provenance

CareSignal explicitly communicates where information originates.

Example:

```text
Patient demographics
Source: Synthetic EHR

Laboratory observations
Source: Synthetic EHR

Priority score
Source: CareSignal Demonstration Rules Engine

Medication information
Source: U.S. FDA openFDA Drug Label API
```

This was intentionally included to emphasize transparency and explainability.

---

## Running Locally

### Backend

Create and activate a Python virtual environment.

```bash
py -m venv .venv
```

Install dependencies:

```bash
py -m pip install -r requirements.txt
```

Start FastAPI:

```bash
py -m fastapi dev app/main.py
```

Backend:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend:

```text
http://localhost:5173
```

---

## Environment Variables

Create a `.env` file locally:

```env
OPENFDA_API_KEY=
```

CareSignal can perform limited openFDA requests without an API key.

Do not commit `.env` files or API keys to GitHub.

---

## Repository Security

The project ignores:

```text
.venv/
.env
__pycache__/
*.pyc
frontend/node_modules/
frontend/dist/
```

---

## Suggested Demo Flow

A short product demonstration can follow this sequence:

**1. Executive view**

Open CareSignal and explain:

> CareSignal converts longitudinal patient records into an executive view of where attention may be needed.

**2. Select the highest-priority patient**

Show the priority score and explain:

> The score is intentionally explainable. CareSignal shows every signal contributing to the classification instead of producing a black-box result.

**3. Show the trend charts**

Demonstrate how repeated laboratory observations reveal change over time.

**4. Open Medication Intelligence**

Select a medication and retrieve FDA information.

Explain:

> CareSignal combines internal patient data with external FDA medication intelligence through a live API integration.

**5. Show Data Provenance**

Conclude with:

> Every major insight identifies where its underlying data originated.

---

## Why This Project Is Different

CareSignal is not simply a CRUD application for patient records.

It demonstrates:

* Longitudinal data analysis
* Explainable rule-based intelligence
* Healthcare data modeling
* External API integration
* Data provenance
* Executive-level visualization
* Full-stack architecture
* REST API design
* Frontend/backend integration

---

## Future Roadmap

Potential future capabilities include:

* FHIR-compatible patient resources
* RxNorm medication normalization
* ClinicalTrials.gov integration
* Configurable prioritization rules
* Historical priority-score tracking
* Population cohort filtering
* Authentication and role-based access
* PostgreSQL persistence
* Event-driven ingestion pipelines
* AI-generated executive summaries grounded in structured clinical data

---

## Disclaimer

CareSignal uses synthetic patient records and demonstration-only prioritization rules.

It is **not a medical device**, diagnostic system, clinical decision system, or substitute for professional medical judgment.

FDA information displayed by CareSignal is retrieved for educational and demonstration purposes.

