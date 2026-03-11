import os
from typing import Any, Dict, List, Optional


SKILL = {
    "name": "search_images",
    "description": "Search images by topic from an image API (default: Pexels).",
    "parameters": {
        "topic": "string",
        "api_url": "string",
        "api_key": "string",
        "per_page": "integer",
        "timeout": "integer",
    },
}


def _require_requests():
    try:
        import requests  # type: ignore
    except Exception as exc:  # pragma: no cover - import guard
        raise RuntimeError(
            "Missing dependency: requests. Install with `pip install requests`."
        ) from exc
    return requests


def search_images(
    topic: str,
    api_url: Optional[str] = None,
    api_key: Optional[str] = None,
    per_page: int = 6,
    timeout: int = 10,
) -> List[Dict[str, Any]]:
    """
    Search images by topic using Pexels API by default.

    Env vars:
    - PEXELS_API_KEY
    - PEXELS_API_URL (optional)
    """
    if not topic:
        raise ValueError("topic is required.")

    api_url = api_url or os.getenv("PEXELS_API_URL") or "https://api.pexels.com/v1/search"
    api_key = api_key or os.getenv("PEXELS_API_KEY")
    if not api_key:
        raise ValueError("api_key is required (or set PEXELS_API_KEY).")

    requests = _require_requests()
    params = {"query": topic, "per_page": per_page}
    headers = {"Authorization": api_key}
    resp = requests.get(api_url, params=params, headers=headers, timeout=timeout)
    resp.raise_for_status()
    data = resp.json()

    photos = data.get("photos", []) if isinstance(data, dict) else []
    results: List[Dict[str, Any]] = []
    for photo in photos:
        if not isinstance(photo, dict):
            continue
        src = photo.get("src") or {}
        results.append(
            {
                "url": src.get("original") or src.get("large") or photo.get("url"),
                "photographer": photo.get("photographer"),
                "raw": photo,
            }
        )
    return results
