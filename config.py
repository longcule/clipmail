import json
from pathlib import Path

_CONFIG_DIR = Path.home() / ".config" / "clipmail"
_CONFIG_FILE = _CONFIG_DIR / "config.json"

DEFAULT_API_URL = "https://r83zgzf.9router.com/v1"
DEFAULT_PROMPT = (
    "You are an email writing assistant.\n"
    "Based on the following text, write a clear and {tone} email.\n"
    "Include: subject line, greeting, body, and sign-off.\n"
    "Keep it concise and natural.\n\n"
    "Input text:\n{text}\n\n"
    "Respond with the email only, no extra explanation."
)


def load() -> dict:
    if not _CONFIG_FILE.exists():
        return {}
    try:
        return json.loads(_CONFIG_FILE.read_text())
    except Exception:
        return {}


def save(api_url: str, api_key: str, prompt: str = "") -> None:
    _CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    _CONFIG_FILE.write_text(json.dumps({"api_url": api_url, "api_key": api_key, "prompt": prompt}))


def is_configured() -> bool:
    cfg = load()
    return bool(cfg.get("api_url") and cfg.get("api_key"))
