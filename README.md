# 🔗 Android URL Opener

Open any URL, deep link, or Intent from the command line via ADB.

## Usage
```bash
# Open HTTP URL
adb shell am start https://example.com

# Open deep link (Maps)
adb shell am start "geo:37.7749,-122.4194"

# YouTube video
adb shell am start "https://youtu.be/dQw4w9WgXcQ"

# Spotify track
adb shell am start "spotify:track:123abc"

# Google Maps directions
adb shell am start "https://maps.google.com?q=Times+Square"
```

## Tools
- `open.sh` — smart URL router
- `open.py` — Intent builder with app selection
