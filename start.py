#!/usr/bin/env python3
"""Render entry point: keeps the free web service awake, then runs bot.py."""
import os
import sys
import threading
import time
import urllib.request

import bot


def keep_alive(url):
    # Render free services sleep after 15 minutes without inbound traffic
    while True:
        time.sleep(600)
        try:
            urllib.request.urlopen(url, timeout=30).close()
        except Exception as exc:
            print(f"keep-alive failed: {exc}", flush=True)


if __name__ == "__main__":
    url = os.environ.get("RENDER_EXTERNAL_URL", "").strip()   # set by Render
    if url:
        threading.Thread(target=keep_alive, args=(url,), daemon=True).start()
    sys.exit(bot.main())
