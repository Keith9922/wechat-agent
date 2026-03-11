import os
import subprocess
import tempfile
from typing import Optional


SKILL = {
    "name": "format_wechat_html",
    "description": "Convert markdown to WeChat-friendly HTML.",
    "parameters": {
        "md_file": "string",
        "md_text": "string",
        "cli_path": "string",
        "timeout": "integer",
    },
}


def _run_cli(md_path: str, cli_path: str, timeout: int) -> str:
    if cli_path.endswith(".js"):
        cmd = ["node", cli_path, md_path]
    else:
        cmd = [cli_path, md_path]
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    if result.returncode != 0:
        raise RuntimeError(
            f"md2wechat cli failed: {result.stderr.strip() or result.stdout.strip()}"
        )
    return result.stdout


def _markdown_to_html(md_text: str) -> str:
    try:
        import markdown  # type: ignore
    except Exception as exc:  # pragma: no cover - import guard
        raise RuntimeError(
            "Missing dependency: markdown. Install with `pip install markdown` "
            "or configure WECHAT_MD2WECHAT_CLI."
        ) from exc
    return markdown.markdown(md_text, extensions=["extra"])


def format_wechat_html(
    md_file: Optional[str] = None,
    md_text: Optional[str] = None,
    cli_path: Optional[str] = None,
    timeout: int = 30,
) -> str:
    """
    Convert markdown to HTML.

    Priority:
    1) CLI (WECHAT_MD2WECHAT_CLI or cli_path)
    2) Python markdown fallback
    """
    if not md_file and md_text is None:
        raise ValueError("md_file or md_text is required.")

    cli_path = cli_path or os.getenv("WECHAT_MD2WECHAT_CLI")
    if cli_path:
        if md_file:
            return _run_cli(md_file, cli_path, timeout=timeout)
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as tmp:
            tmp.write(md_text or "")
            tmp_path = tmp.name
        return _run_cli(tmp_path, cli_path, timeout=timeout)

    if md_text is None:
        with open(md_file, "r", encoding="utf-8") as f:
            md_text = f.read()

    return _markdown_to_html(md_text or "")
