#!/usr/bin/env python3
import subprocess, sys, argparse

def adb(cmd):
    r = subprocess.run(f"adb shell {cmd}", shell=True, capture_output=True, text=True)
    return r.stdout.strip()

def open_url(url, app=None):
    escaped = url.replace("'", "\\'").replace('"', '\\"')
    if url.startswith("http"):
        adb(f"am start -a android.intent.action.VIEW -d '{url}'")
        print(f"✓ Opened: {url}")
    elif "://" in url:
        adb(f"am start -a android.intent.action.VIEW -d '{url}'")
        print(f"✓ Deep link: {url}")
    else:
        print(f"Invalid URL: {url}")
        sys.exit(1)

def open_app(pkg):
    result = adb(f"monkey -p {pkg} -c android.intent.category.LAUNCHER 1")
    if "Events injected" in result:
        print(f"✓ Launched: {pkg}")
    else:
        print(f"✗ Failed: {pkg}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("url", help="URL or package name")
    parser.add_argument("--app", help="Force app")
    args = parser.parse_args()
    
    if args.url.startswith("com.") or args.url.startswith("org."):
        open_app(args.url)
    else:
        open_url(args.url, args.app)
