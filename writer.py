from typing import Iterable, List, Optional


SKILL = {
    "name": "generate_article",
    "description": "Generate a markdown draft for a WeChat article from title and topics.",
    "parameters": {
        "title": "string",
        "topics": "array",
        "outline": "array",
        "style": "string",
        "author": "string",
    },
}


def _normalize_list(value: Optional[Iterable[str]]) -> List[str]:
    if value is None:
        return []
    return [str(v).strip() for v in value if str(v).strip()]


def generate_article(
    title: str,
    topics: Optional[Iterable[str]] = None,
    outline: Optional[Iterable[str]] = None,
    style: str = "official",
    author: Optional[str] = None,
) -> str:
    """
    Generate a basic markdown article draft.
    This is a lightweight placeholder; replace with your LLM pipeline if needed.
    """
    topics_list = _normalize_list(topics)
    outline_list = _normalize_list(outline)

    lines: List[str] = []
    lines.append(f"# {title}")
    if author:
        lines.append(f"\n*Author: {author}*")

    lines.append("\n## Intro")
    if style == "official":
        lines.append(
            "This article provides a concise overview of the key points and practical takeaways."
        )
    else:
        lines.append("Here is a quick take on the topics below.")

    if topics_list:
        lines.append("\n## Key Topics")
        for t in topics_list:
            lines.append(f"- {t}")

    if outline_list:
        for i, section in enumerate(outline_list, start=1):
            lines.append(f"\n## {i}. {section}")
            lines.append("Add your content here.")

    lines.append("\n## Summary")
    lines.append("Key points are summarized above. You can refine and expand each section.")

    return "\n".join(lines).strip() + "\n"
