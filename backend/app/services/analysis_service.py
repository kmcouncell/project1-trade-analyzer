import logging

import httpx

from app.core.config import get_settings

logger = logging.getLogger(__name__)


async def generate_risk_analysis(summary: dict) -> dict:
    settings = get_settings()
    fallback = {
        "risk_analysis": "Automated analysis unavailable. Using fallback summary.",
        "suggestions": [
            "Review position sizing to reduce concentrated exposure.",
            "Set stop-loss rules for downside protection.",
        ],
    }

    if not settings.openai_api_key:
        return fallback

    prompt = (
        "You are a risk analyst. Based on this portfolio summary, provide a short risk analysis "
        "and 3 suggestions in JSON format with keys risk_analysis and suggestions.\n"
        f"Summary: {summary}"
    )

    payload = {
        "model": settings.openai_model,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.3,
    }
    headers = {"Authorization": f"Bearer {settings.openai_api_key}"}

    try:
        async with httpx.AsyncClient(timeout=settings.openai_timeout_seconds) as client:
            response = await client.post(settings.openai_api_url, json=payload, headers=headers)
            response.raise_for_status()
            result = response.json()
    except (httpx.TimeoutException, httpx.HTTPError, ValueError) as exc:
        logger.exception("OpenAI request failed: %s", exc)
        return fallback

    try:
        content = result["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError):
        return fallback

    return {
        "risk_analysis": content,
        "suggestions": ["Diversify across symbols.", "Track rolling drawdown weekly."],
    }
