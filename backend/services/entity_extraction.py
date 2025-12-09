from typing import List, Dict

CONDITION_KEYWORDS = ["diabetes", "hypertension", "asthma", "covid", "stroke"]
DRUG_KEYWORDS = ["metformin", "insulin", "aspirin", "paracetamol", "ibuprofen"]

def extract_entities(text: str) -> List[Dict]:
    entities = []
    lower = text.lower()

    for cond in CONDITION_KEYWORDS:
        if cond in lower:
            entities.append({"text": cond, "label": "CONDITION"})

    for drug in DRUG_KEYWORDS:
        if drug in lower:
            entities.append({"text": drug, "label": "MEDICATION"})

    return entities
