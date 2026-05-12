#!/usr/bin/env bash
set -e

if [ ! -d "venv" ]; then
    echo "==> Creating virtual environment..."
    python3 -m venv venv
fi

PIP="./venv/bin/pip"

echo "==> Installing dependencies..."
$PIP install --quiet --upgrade pip
$PIP install --quiet PyQt6 requests pyinstaller

OS=$(uname)

if [ "$OS" = "Darwin" ]; then
    echo "==> Building for macOS..."
    ./venv/bin/pyinstaller --noconfirm --clean clipmail.spec
    echo ""
    echo "Done! dist/ClipMail.app"
    echo "Run: open dist/ClipMail.app"
else
    echo "==> Building for Linux..."
    if ! dpkg -l libxcb-cursor0 &>/dev/null 2>&1; then
        echo "==> Installing system Qt deps (needs sudo)..."
        sudo apt-get install -y -q libxcb-cursor0 libxcb-xinerama0 libayatana-appindicator3-1 2>/dev/null || true
    fi
    ./venv/bin/pyinstaller \
        --noconfirm --clean \
        --name "clipmail" \
        --onedir \
        --hidden-import PyQt6.sip \
        --hidden-import requests \
        --hidden-import charset_normalizer \
        --hidden-import certifi \
        main.py
    echo ""
    echo "Done! dist/clipmail/clipmail"
    echo "Run: ./dist/clipmail/clipmail"
fi
