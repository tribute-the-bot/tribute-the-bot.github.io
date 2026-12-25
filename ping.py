#!/usr/bin/env python3
"""Tells IndexNow search engines about every URL in the sitemap. Run after the pages are live."""
import json, re, urllib.request
from pathlib import Path
ROOT = Path(__file__).parent
key = (ROOT / 'indexnow.key').read_text().strip()
urls = re.findall(r'<loc>(.*?)</loc>', (ROOT / 'docs/sitemap.xml').read_text())
body = {'host': 'tribute-the-bot.github.io', 'key': key, 'urlList': urls}
for api in ('https://api.indexnow.org/indexnow', 'https://yandex.com/indexnow'):
    req = urllib.request.Request(api, json.dumps(body).encode(), {'Content-Type': 'application/json; charset=utf-8', 'User-Agent': 'indexnow-ping'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(api, r.status, r.read(200).decode(errors='replace'))
    except urllib.error.HTTPError as e:
        print(api, e.code, e.read(300).decode(errors='replace'))
