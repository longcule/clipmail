import json
import requests
import config


def generate_email(text: str, tone: str = "professional") -> str:
    cfg = config.load()
    api_url = cfg.get("api_url", config.DEFAULT_API_URL)
    api_key = cfg.get("api_key", "")
    if not api_key:
        raise ValueError("API key not configured. Open Settings to add your key.")

    prompt_template = cfg.get("prompt") or config.DEFAULT_PROMPT
    prompt = prompt_template.format(text=text, tone=tone)

    payload = {
        "model": "cc/claude-sonnet-4-6",
        "stream": True,
        "messages": [{"role": "user", "content": prompt}],
    }

    response = requests.post(
        f"{api_url}/chat/completions",
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        json=payload,
        stream=True,
        timeout=60,
    )
    response.raise_for_status()

    result = []
    for line in response.iter_lines():
        if not line:
            continue
        line = line.decode("utf-8") if isinstance(line, bytes) else line
        if line.startswith("data: "):
            data = line[6:]
            if data == "[DONE]":
                break
            chunk = json.loads(data)
            content = chunk["choices"][0]["delta"].get("content") or ""
            result.append(content)

    return "".join(result)
