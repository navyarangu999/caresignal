from datetime import date

from pydantic import BaseModel


class Medication(BaseModel):
    name: str
    dosage: str
    frequency: str


class LabRecord(BaseModel):
    date: date
    glucose: float
    cholesterol: float
    hemoglobin: float


class Patient(BaseModel):
    patientId: str
    name: str
    age: int
    gender: str
    sourceSystem: str
    lastUpdated: date
    conditions: list[str]
    medications: list[Medication]
    labHistory: list[LabRecord]