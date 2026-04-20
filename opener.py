#!/usr/bin/env python3
import subprocess, json, argparse
from pathlib import Path
from datetime import datetime

HISTORY = Path.home() / ".adb_url_history.json"

def adb(cmd):
    r = subprocess.run(f"adb shell {cmd}", shell=True, capture_output=True, text=True)
    return r.stdout.strip()

def open_url(url, app=None):
    cmd = f"am start -a android.intent.action.VIEW -d '{url}'"
    if app: cmd += f" {app}"
    result = adb(cmd)
    
    # Log history
    h = []
    if HISTORY.exists():
        with open(HISTORY) as f: h = json.load(f)
    h.append({"url": url, "app": app or "default", "time": datetime.now().isoformat()})
    with open(HISTORY, "w") as f: json.dump(h[-50:], f)
    return "Error" not in result

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("url", nargs="?")
    parser.add_argument("--history", action="store_true")
    parser.add_argument("--app")
    args = parser.parse_args()

    if args.history:
        if HISTORY.exists():
            with open(HISTORY) as f:
                h = json.load(f)
            print(f"📜 History ({len(h)} URLs):")
            for i in h[-10:]:
                print(f"  {i['time'][:16]} | {i['app']} | {i['url'][:50]}")
        return

    if not args.url: parser.print_help(); return
    
    print(f"📱 Opening: {args.url}")
    ok = open_url(args.url, args.app)
    print(f"{'✓' if ok else '✗'} {'Opened' if ok else 'Failed'}")
