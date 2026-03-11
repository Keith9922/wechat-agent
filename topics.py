import os
from typing import Any, Dict, List, Optional


SKILL = {
    "name": "get_hot_topics",
    "description": "Fetch hot topics from an HTTP API and return a normalized list.",
    "parameters": {
        "api_url": "string",
        "top_n": "integer",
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


def _normalize_topics(data: Any, top_n: int) -> List[Dict[str, Any]]:
    if isinstance(data, dict):
        items = data.get("items") or data.get("data") or data.get("list")
    else:
        items = None

    if items is None:
        if isinstance(data, list):
            items = data
        else:
            return [{"title": str(data)}][:top_n]

    normalized: List[Dict[str, Any]] = []
    for item in items:
        if isinstance(item, dict):
            title = item.get("title") or item.get("name") or item.get("keyword")
            normalized.append({"title": title or str(item), "raw": item})
        else:
            normalized.append({"title": str(item), "raw": item})
        if len(normalized) >= top_n:
            break
    return normalized


def get_hot_topics(
    api_url: Optional[str] = None,
    top_n: int = 10,
    timeout: int = 10,
) -> List[Dict[str, Any]]:
    """
    Fetch hot topics from HTTP API.

    api_url defaults to env HOT_TOPICS_API_URL.
    """
    api_url = api_url or os.getenv("HOT_TOPICS_API_URL")
    if not api_url:
        raise ValueError("api_url is required (or set HOT_TOPICS_API_URL).")

    requests = _require_requests()
    resp = requests.get(api_url, timeout=timeout)
    resp.raise_for_status()
    data = resp.json()

    return _normalize_topics(data, top_n=top_n)
