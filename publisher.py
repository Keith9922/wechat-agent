import os
from typing import Any, Dict, Optional


SKILLS = [
    {
        "name": "publish_wechat_article",
        "description": "Publish a WeChat article from a markdown file.",
        "parameters": {
            "title": "string",
            "markdown_file": "string",
            "appid": "string",
            "secret": "string",
        },
    },
    {
        "name": "create_wechat_draft",
        "description": "Create a WeChat draft with HTML content.",
        "parameters": {
            "title": "string",
            "html": "string",
            "appid": "string",
            "secret": "string",
        },
    },
]


def publish_wechat_article(
    title: str,
    markdown_file: str,
    appid: Optional[str] = None,
    secret: Optional[str] = None,
) -> str:
    """
    Publish article via wechat-publisher.
    """
    try:
        from wechat_publisher import Publisher  # type: ignore
    except Exception as exc:  # pragma: no cover - import guard
        raise RuntimeError(
            "Missing dependency: wechat-publisher. "
            "Install with `pip install git+https://github.com/penxxy/wechat-publisher.git`."
        ) from exc

    appid = appid or os.getenv("WECHAT_APPID")
    secret = secret or os.getenv("WECHAT_SECRET")
    if not appid or not secret:
        raise ValueError("appid and secret are required (or set WECHAT_APPID/WECHAT_SECRET).")

    publisher = Publisher(appid=appid, secret=secret)
    publisher.publish(md_file=markdown_file)
    return f"published: {title}"


def create_wechat_draft(
    title: str,
    html: str,
    appid: Optional[str] = None,
    secret: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Create draft via wechatpy.
    """
    try:
        from wechatpy import WeChatClient  # type: ignore
    except Exception as exc:  # pragma: no cover - import guard
        raise RuntimeError(
            "Missing dependency: wechatpy. Install with `pip install wechatpy`."
        ) from exc

    appid = appid or os.getenv("WECHAT_APPID")
    secret = secret or os.getenv("WECHAT_SECRET")
    if not appid or not secret:
        raise ValueError("appid and secret are required (or set WECHAT_APPID/WECHAT_SECRET).")

    client = WeChatClient(appid, secret)
    draft = {"articles": [{"title": title, "content": html}]}
    return client.draft.add(draft)
