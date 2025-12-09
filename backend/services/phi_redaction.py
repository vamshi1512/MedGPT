import re
from typing import Tuple

NAME_PATTERN = re.compile(r"\b([A-Z][a-z]+ [A-Z][a-z]+)\b")
EMAIL_PATTERN = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_PATTERN = re.compile(r"\+?\d[\d\s\-]{7,}\d")
DOB_PATTERN = re.compile(r"\b(19|20)\d{2}[-/](0[1-9]|1[0-2])[-/](0[1-9]|[12]\d|3[01])\b")

REDACTION_TOKEN = "[REDACTED]"

def redact_phi(text: str) -> Tuple[str, dict]:
    redacted = text
    stats = {
        "names": 0,
        "emails": 0,
        "phones": 0,
        "dobs": 0,
    }

    def _sub_count(pattern, key, input_text):
        matches = list(pattern.finditer(input_text))
        stats[key] += len(matches)
        return pattern.sub(REDACTION_TOKEN, input_text)

    redacted = _sub_count(NAME_PATTERN, "names", redacted)
    redacted = _sub_count(EMAIL_PATTERN, "emails", redacted)
    redacted = _sub_count(PHONE_PATTERN, "phones", redacted)
    redacted = _sub_count(DOB_PATTERN, "dobs", redacted)

    return redacted, stats
