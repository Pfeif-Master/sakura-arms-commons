#!/usr/bin/env bash
# setup.sh — Download and extract the official BakaFire commons packs
# Run this locally. Images are NOT committed to the repo (see USAGE.md).
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

NA_URL="https://main-bakafire.ssl-lolipop.jp/furuyoni/na/dl/furuyoni_commons_na.zip"
PETIT_URL="https://main-bakafire.ssl-lolipop.jp/furuyoni/na/dl/furuyoni_commons_petit.zip"
RE_URL="https://df32weruywl84.cloudfront.net/furuyoni_commons_re.zip"

echo "=== BakaFire Commons Setup ==="
echo ""

# --- NA (New Act) pack ---
NA_ZIP="furuyoni_commons_na.zip"
if [ -d "furuyoni_commons_na" ]; then
    echo "[SKIP] NA pack already extracted"
else
    if [ ! -f "$NA_ZIP" ]; then
        echo "[DOWNLOAD] NA pack (~830 MB)..."
        curl -L -o "$NA_ZIP" "$NA_URL"
        echo "[OK] Downloaded: $NA_ZIP"
    fi
    echo "[EXTRACT] NA pack..."
    python3 -c "
import zipfile
z = zipfile.ZipFile('$NA_ZIP')
z.extractall('.')
z.close()
print('Done.')
"
    echo "[OK] NA pack extracted to furuyoni_commons_na/"
fi

# --- Petit pack ---
PETIT_ZIP="furuyoni_commons_petit.zip"
if [ -d "furuyoni_commons_petit" ]; then
    echo "[SKIP] Petit pack already extracted"
else
    if [ ! -f "$PETIT_ZIP" ]; then
        echo "[DOWNLOAD] Petit pack..."
        curl -L -o "$PETIT_ZIP" "$PETIT_URL"
        echo "[OK] Downloaded: $PETIT_ZIP"
    fi
    echo "[EXTRACT] Petit pack..."
    python3 -c "
import zipfile
z = zipfile.ZipFile('$PETIT_ZIP')
z.extractall('.')
z.close()
print('Done.')
"
    echo "[OK] Petit pack extracted to furuyoni_commons_petit/"
fi

# --- RE (Reprise) pack ---
RE_ZIP="furuyoni_commons_re.zip"
if [ -d "furuyoni_commons_re" ]; then
    echo "[SKIP] RE pack already extracted"
else
    if [ ! -f "$RE_ZIP" ]; then
        echo "[DOWNLOAD] RE pack (~1.5 GB)..."
        curl -L -o "$RE_ZIP" "$RE_URL"
        echo "[OK] Downloaded: $RE_ZIP"
    fi
    echo "[EXTRACT] RE pack..."
    python3 -c "
import zipfile
z = zipfile.ZipFile('$RE_ZIP')
z.extractall('.')
z.close()
print('Done.')
"
    echo "[OK] RE pack extracted to furuyoni_commons_re/"
fi

echo ""
echo "=== Setup complete ==="
echo ""
echo "Packs extracted:"
echo "  furuyoni_commons_na/    — NA (New Act) edition cards (660 cards, seasonal revisions)"
echo "  furuyoni_commons_petit/ — Smaller subset of NA assets"
echo "  furuyoni_commons_re/    — RE (Reprise) edition cards (275 cards) + archived NA + Second Act"
echo ""
echo "See USAGE.md for license terms and restrictions."