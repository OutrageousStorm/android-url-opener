#!/bin/bash
# open.sh -- Open URL or deep link on Android
# Usage: ./open.sh "https://example.com"
#        ./open.sh "spotify:track:123"
#        ./open.sh "geo:37.7749,-122.4194"

URL="$1"
[[ -z "$URL" ]] && echo "Usage: $0 <url>" && exit 1

echo "Opening: $URL"
adb shell am start -a android.intent.action.VIEW -d "$URL"
