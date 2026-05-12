# ClipMail

Copy any text → a floating toolbar appears near your cursor → click ✉️ → AI drafts a ready-to-send email.

Runs as a system-tray app on **macOS** and **Linux**.

## How it works

1. ClipMail monitors your clipboard in the background.
2. When you copy text, a small toolbar pops up near your cursor.
3. Click the email button — a popup appears with an AI-drafted email (subject, greeting, body, sign-off).
4. Edit if needed, then copy and send.

Settings (API key, endpoint, system prompt) are stored in `~/.config/clipmail/config.json`.

## Requirements

- Python 3.10+
- PyQt6
- An API key for any OpenAI-compatible endpoint (Claude, OpenAI, local Ollama, etc.)

## Setup

```bash
cd clipmail
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

On first launch, a **Setup** dialog asks for your API URL and API key. Fill these in and click **Save & Start**.

Default API endpoint: `https://r83zgzf.9router.com/v1`  
Default model: `cc/claude-sonnet-4-6`

You can point it at any OpenAI-compatible endpoint (OpenAI, Anthropic via proxy, Ollama, etc.) by changing the API URL in Settings.

## Build a standalone app

Use the included script to build a self-contained binary with PyInstaller:

```bash
bash build.sh
```

- **macOS** → `dist/ClipMail.app` — run with `open dist/ClipMail.app`
- **Linux** → `dist/clipmail/clipmail` — run directly

## macOS: Accessibility permission

ClipMail needs Accessibility access to detect cursor position and show the toolbar in the right place.

**System Settings → Privacy & Security → Accessibility → add Terminal** (or your Python binary / ClipMail.app).

## Settings

Open the tray icon → **Settings…** to change:

| Field | Description |
|---|---|
| API URL | Base URL of any OpenAI-compatible endpoint |
| API Key | Your API key (`sk-...`) |
| System Prompt | Customize how the email is drafted; supports `{text}` and `{tone}` placeholders |

## Logs

Crash logs are written to `~/Library/Logs/ClipMail/clipmail.log` (macOS).

## Use with Ollama (local, no API key needed)

1. Install and start [Ollama](https://ollama.com).
2. Pull a model: `ollama pull llama3`
3. In Settings, set **API URL** to `http://localhost:11434/v1` and **API Key** to any non-empty string (e.g. `ollama`).
