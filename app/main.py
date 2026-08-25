from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.models import Patient

from app.service import (
    load_patient,
    load_all_patients
)

from app.risk_engine import (
    analyze_patient,
    build_patient_intelligence
)

from app.fda_service import (
    fetch_fda_drug_intelligence
)


app = FastAPI(
    title="CareSignal",
    description=(
        "Patient Risk Intelligence from Clinical Data. "
        "Educational prototype using synthetic patient records."
    ),
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "https://caresignal-lsz6qkvgk-navyarangu999s-projects.vercel.app/"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.get("/")
def home():

    return {
        "product": "CareSignal",
        "tagline": "Patient Risk Intelligence from Clinical Data",
        "status": "operational",
        "documentation": "/docs"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


@app.get(
    "/patients",
    response_model=list[Patient]
)
def get_patients():

    return load_all_patients()


@app.get(
    "/patients/{patient_id}",
    response_model=Patient
)
def get_patient(patient_id: str):

    return load_patient(patient_id)


@app.get(
    "/patients/{patient_id}/intelligence"
)
def patient_intelligence(patient_id: str):

    patient = load_patient(patient_id)

    return build_patient_intelligence(
        patient
    )


@app.get("/executive-dashboard")
def executive_dashboard():

    patients = load_all_patients()

    analyzed_patients = []

    for patient in patients:

        analysis = analyze_patient(
            patient
        )

        analyzed_patients.append(
            {
                "patientId":
                    patient.patientId,

                "name":
                    patient.name,

                "age":
                    patient.age,

                "priorityScore":
                    analysis["score"],

                "priorityLevel":
                    analysis["level"],

                "glucoseTrend":
                    analysis["trends"]
                    ["glucose"]
                    ["direction"],

                "cholesterolTrend":
                    analysis["trends"]
                    ["cholesterol"]
                    ["direction"],

                "primaryReasons":
                    analysis["reasons"][:3]
            }
        )

    analyzed_patients.sort(
        key=lambda item:
            item["priorityScore"],
        reverse=True
    )

    high_priority = sum(
        1
        for patient in analyzed_patients
        if patient["priorityLevel"] == "HIGH"
    )

    moderate_priority = sum(
        1
        for patient in analyzed_patients
        if patient["priorityLevel"] == "MODERATE"
    )

    low_priority = sum(
        1
        for patient in analyzed_patients
        if patient["priorityLevel"] == "LOW"
    )

    rising_glucose = sum(
        1
        for patient in analyzed_patients
        if patient["glucoseTrend"] == "RISING"
    )

    rising_cholesterol = sum(
        1
        for patient in analyzed_patients
        if patient["cholesterolTrend"] == "RISING"
    )

    return {
        "population": {
            "totalPatients":
                len(analyzed_patients),

            "highPriority":
                high_priority,

            "moderatePriority":
                moderate_priority,

            "lowPriority":
                low_priority
        },

        "populationSignals": {
            "risingGlucose":
                rising_glucose,

            "risingCholesterol":
                rising_cholesterol
        },

        "executiveBrief": (
            f"CareSignal analyzed "
            f"{len(analyzed_patients)} synthetic patient records. "
            f"{high_priority} patient(s) are high priority, "
            f"{moderate_priority} are moderate priority, and "
            f"{rising_glucose} show a rising glucose pattern."
        ),

        "priorityPatients":
            analyzed_patients,

        "disclaimer": (
            "CareSignal is an educational prototype. "
            "Priority classifications are demonstration rules "
            "and not validated clinical risk scores."
        )
    }


@app.get(
    "/medications/{drug_name}/intelligence"
)
def medication_intelligence(
    drug_name: str
):

    return fetch_fda_drug_intelligence(
        drug_name
    )