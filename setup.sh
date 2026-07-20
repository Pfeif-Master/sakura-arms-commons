#!/usr/bin/env bash
# setup.sh — Download and extract the official 新幕ふるよにコモンズ
# Run this locally. Images are NOT committed to the repo (see USAGE.md).
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

FULL_URL="https://main-bakafire.ssl-lolipop.jp/furuyoni/na/dl/furuyoni_commons_na.zip"
PETIT_URL="https://main-bakafire.ssl-lolipop.jp/furuyoni/na/dl/furuyoni_commons_petit.zip"

echo "=== 新幕ふるよにコモンズ Setup ==="
echo ""

# --- Full pack ---
FULL_ZIP="furuyoni_commons_na.zip"
if [ -d "furuyoni_commons_na" ]; then
    echo "[SKIP] Full pack already extracted (furuyoni_commons_na/ exists)"
else
    if [ ! -f "$FULL_ZIP" ]; then
        echo "[DOWNLOAD] Full pack (~830 MB)..."
        curl -L -o "$FULL_ZIP" "$FULL_URL"
        echo "[OK] Downloaded: $FULL_ZIP"
    fi
    echo "[EXTRACT] Full pack..."
    python3 -c "
import zipfile, os
z = zipfile.ZipFile('$FULL_ZIP')
z.extractall('.')
z.close()
print('Done.')
"
    echo "[OK] Full pack extracted to furuyoni_commons_na/"
fi

# --- Petit pack ---
PETIT_ZIP="furuyoni_commons_petit.zip"
if [ -d "furuyoni_commons_petit" ]; then
    echo "[SKIP] Petit pack already extracted (furuyoni_commons_petit/ exists)"
else
    if [ ! -f "$PETIT_ZIP" ]; then
        echo "[DOWNLOAD] Petit pack..."
        curl -L -o "$PETIT_ZIP" "$PETIT_URL"
        echo "[OK] Downloaded: $PETIT_ZIP"
    fi
    echo "[EXTRACT] Petit pack..."
    python3 -c "
import zipfile, os
z = zipfile.ZipFile('$PETIT_ZIP')
z.extractall('.')
z.close()
print('Done.')
"
    echo "[OK] Petit pack extracted to furuyoni_commons_petit/"
fi

echo ""
echo "=== Setup complete ==="
echo ""
echo "Contents:"
echo "  furuyoni_commons_na/   — Full resource pack"
echo "  furuyoni_commons_petit/ — Smaller subset (if downloaded)"
echo ""
echo "See USAGE.md for license terms and restrictions."