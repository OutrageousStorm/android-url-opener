#!/usr/bin/env python3
"""
url_opener.py -- Open URLs, deep links, and intents on Android device
Usage: python3 url_opener.py https://google.com
       python3 url_opener.py --intent android.intent.action.VIEW
       python3 url_opener.py --app com.chrome.android https://example.com
"""
import subprocess, argparse, sys

def adb(cmd):
    subprocess.run(f"adb shell {cmd}", shell=True, capture_output=True)

def open_url(url, app=None):
    if app:
        adb(f'am start -a android.intent.action.VIEW -n {app} -d "{url}"')
    else:
        adb(f'am start -a android.intent.action.VIEW -d "{url}"')
    print(f"✓ Opened: {url}")

def open_deep_link(scheme, host, path=""):
    url = f"{scheme}://{host}/{path}"
    open_url(url)

def open_app(pkg):
    adb(f"am start {pkg}")
    print(f"✓ Opened: {pkg}")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("url", nargs="?")
    parser.add_argument("--app", help="Specific app package to open with")
    parser.add_argument("--scheme", help="Deep link scheme (e.g., fb, twitter)")
    parser.add_argument("--list-apps", action="store_true")
    args = parser.parse_args()

    if args.list_apps:
        r = subprocess.run("adb shell pm list packages -3", shell=True, capture_output=True, text=True)
        print("Installed apps:")
        for line in r.stdout.splitlines():
            print(f"  {line.split(':')[1]}")
        return

    if not args.url and not args.scheme:
        parser.print_help()
        return

    if args.url:
        open_url(args.url, args.app)
    elif args.scheme:
        # e.g., --scheme facebook (opens Facebook app)
        apps = {
            "facebook": "com.facebook.katana",
            "twitter": "com.twitter.android",
            "instagram": "com.instagram.android",
            "whatsapp": "com.whatsapp",
            "telegram": "org.telegram.messenger",
            "youtube": "com.google.android.youtube",
        }
        pkg = apps.get(args.scheme, args.scheme)
        open_app(pkg)

if __name__ == "__main__":
    main()
