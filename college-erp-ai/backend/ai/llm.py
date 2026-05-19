from fastapi import HTTPException
from groq import Groq

from config import get_settings


def chat_completion(prompt: str) -> str:
    settings = get_settings()
    if not settings.groq_api_key:
        raise HTTPException(status_code=503, detail="GROQ_API_KEY is not configured")

    client = Groq(api_key=settings.groq_api_key)
    completion = client.chat.completions.create(
        model=settings.groq_model,
        messages=[
            {"role": "system", "content": "You are a safe ERP assistant. Follow the provided agent, skill, and database rules exactly."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.2,
        max_tokens=1400,
    )
    return completion.choices[0].message.content or ""
