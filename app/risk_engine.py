from app.models import Patient


def calculate_trend(values: list[float]):

    if not values:
        return {
            "direction": "UNKNOWN",
            "start": None,
            "latest": None,
            "change": 0
        }

    if len(values) == 1:
        return {
            "direction": "STABLE",
            "start": values[0],
            "latest": values[0],
            "change": 0
        }

    start = values[0]
    latest = values[-1]

    change = round(latest - start, 2)

    if change >= 10:
        direction = "RISING"

    elif change <= -10:
        direction = "FALLING"

    else:
        direction = "STABLE"

    return {
        "direction": direction,
        "start": start,
        "latest": latest,
        "change": change
    }


def analyze_patient(patient: Patient):

    glucose_values = [
        record.glucose
        for record in patient.labHistory
    ]

    cholesterol_values = [
        record.cholesterol
        for record in patient.labHistory
    ]

    glucose_trend = calculate_trend(glucose_values)
    cholesterol_trend = calculate_trend(cholesterol_values)

    latest = patient.labHistory[-1]

    score = 0
    reasons = []

    # Demonstration prioritization rules only.
    # Not a validated clinical risk model.

    if latest.glucose > 125:
        score += 25
        reasons.append(
            "Latest glucose exceeds the demo monitoring threshold"
        )

    if latest.cholesterol > 200:
        score += 15
        reasons.append(
            "Latest cholesterol exceeds the demo monitoring threshold"
        )

    if glucose_trend["direction"] == "RISING":
        score += 20
        reasons.append(
            f"Glucose increased by {glucose_trend['change']} "
            "across recorded observations"
        )

    if cholesterol_trend["direction"] == "RISING":
        score += 15
        reasons.append(
            f"Cholesterol increased by {cholesterol_trend['change']} "
            "across recorded observations"
        )

    if patient.age >= 60:
        score += 10
        reasons.append(
            "Age contributes to the demo prioritization model"
        )

    if len(patient.conditions) >= 2:
        score += 10
        reasons.append(
            "Multiple recorded chronic conditions"
        )

    score = min(score, 100)

    if score >= 70:
        level = "HIGH"

    elif score >= 40:
        level = "MODERATE"

    else:
        level = "LOW"

    return {
        "score": score,
        "level": level,

        "trends": {
            "glucose": glucose_trend,
            "cholesterol": cholesterol_trend
        },

        "reasons": reasons,

        "latestLabs": {
            "date": str(latest.date),
            "glucose": latest.glucose,
            "cholesterol": latest.cholesterol,
            "hemoglobin": latest.hemoglobin
        }
    }


def generate_patient_summary(patient: Patient):

    analysis = analyze_patient(patient)

    conditions = ", ".join(patient.conditions)

    return (
        f"{patient.name} is a {patient.age}-year-old "
        f"{patient.gender.lower()} patient with recorded conditions "
        f"including {conditions}. "
        f"CareSignal assigned a demonstration priority score of "
        f"{analysis['score']} out of 100. "
        f"The glucose pattern is "
        f"{analysis['trends']['glucose']['direction'].lower()} "
        f"and the cholesterol pattern is "
        f"{analysis['trends']['cholesterol']['direction'].lower()}."
    )


def build_patient_intelligence(patient: Patient):

    analysis = analyze_patient(patient)

    return {
        "patient": patient.model_dump(),

        "priorityAnalysis": analysis,

        "summary": generate_patient_summary(patient),

        "provenance": [
            {
                "data": "Patient record",
                "source": patient.sourceSystem,
                "lastUpdated": str(patient.lastUpdated)
            },
            {
                "data": "Laboratory observations",
                "source": patient.sourceSystem,
                "lastUpdated": str(patient.labHistory[-1].date)
            },
            {
                "data": "Priority score",
                "source": "CareSignal Demonstration Rules Engine",
                "lastUpdated": "Calculated on request"
            }
        ],

        "disclaimer": (
            "CareSignal is an educational prototype using synthetic data. "
            "The priority score is not a validated medical risk score "
            "and must not be used for diagnosis or treatment."
        )
    }