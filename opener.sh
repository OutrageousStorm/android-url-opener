#!/bin/bash
URL="${1:?Usage: $0 <url>}"
APP="$2"

if [[ -z "$URL" ]]; then echo "Usage: $0 <url> [app]"; exit 1; fi

if [[ -z "$APP" ]]; then
    adb shell am start -a android.intent.action.VIEW -d "$URL"
else
    adb shell am start -a android.intent.action.VIEW -d "$URL" "$APP"
fi

echo "✓ Opened: $URL"
