import logging
import httpx

from app.config import settings

logger = logging.getLogger(__name__)


class OllamaTimeoutError(Exception):
    pass


class OllamaUnavailableError(Exception):
    pass


async def generate(prompt: str) -> str:
    payload = {
        "model": settings.ollama_model,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0.1, "num_predict": 1024},
    }
    try:
        async with httpx.AsyncClient(timeout=15.0) as client:
            response = await client.post(
                f"{settings.ollama_url}/api/generate", json=payload
            )
            response.raise_for_status()
            return response.json().get("response", "").strip()
    except httpx.TimeoutException as e:
        logger.error(f"Ollama timeout: {e}")
        raise OllamaTimeoutError("LLM inference timed out") from e
    except httpx.HTTPError as e:
        logger.error(f"Ollama HTTP error: {e}")
        raise OllamaUnavailableError("Ollama service unavailable") from e
