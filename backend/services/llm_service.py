from typing import Dict
import requests
from config import Config

OPENAI_API_KEY = Config.OPENAI_API_KEY

def generate_summary(redacted_text: str) -> str:
    if not OPENAI_API_KEY:
        return redacted_text[:300] + ("..." if len(redacted_text) > 300 else "")

    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json",
    }
    prompt = (
        "You are a clinical summarization assistant. "
        "Given the following redacted patient note, create a concise summary "
        "highlighting chief complaint, relevant history, vitals, and suggested next steps.\n\n"
        f"NOTE:\n{redacted_text}"
    )
    payload = {
        "model": "gpt-4.1-mini",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.2,
    }
    resp = requests.post(
        "https://api.openai.com/v1/chat/completions",
        headers=headers,
        json=payload,
        timeout=30,
    )
    resp.raise_for_status()
    data = resp.json()
    return data["choices"][0]["message"]["content"].strip()
