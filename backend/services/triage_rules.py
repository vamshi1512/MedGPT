from typing import Dict

def classify_triage(vitals: Dict, symptoms: str) -> str:
    hr = float(vitals.get("heart_rate", 0) or 0)
    systolic = float(vitals.get("systolic_bp", 0) or 0)
    temp = float(vitals.get("temperature", 0) or 0)
    oxygen = float(vitals.get("spo2", 98) or 98)

    symptoms_lower = (symptoms or "").lower()

    if hr > 130 or systolic < 90 or oxygen < 90:
        return "RED - Immediate"

    if "chest pain" in symptoms_lower or "shortness of breath" in symptoms_lower:
        return "YELLOW - Urgent"

    if temp > 38.5:
        return "YELLOW - Urgent"

    return "GREEN - Routine"
