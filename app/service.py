import json
from pathlib import Path

from fastapi import HTTPException

from app.models import Patient


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


PATIENT_FILES = {
    "P1001": "patient_001.json",
    "P1002": "patient_002.json",
    "P1003": "patient_003.json",
}


def load_patient(patient_id: str) -> Patient:

    patient_id = patient_id.upper()

    filename = PATIENT_FILES.get(patient_id)

    if not filename:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    file_path = DATA_DIR / filename

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            patient_data = json.load(file)

        return Patient(**patient_data)

    except FileNotFoundError:
        raise HTTPException(
            status_code=500,
            detail="Patient JSON file is missing"
        )

    except json.JSONDecodeError:
        raise HTTPException(
            status_code=500,
            detail="Patient JSON is invalid"
        )


def load_all_patients() -> list[Patient]:

    patients = []

    for patient_id in PATIENT_FILES:
        patients.append(load_patient(patient_id))

    return patients