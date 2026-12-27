#!/usr/bin/env python3
"""Заходы на страницы блога по счётчику Abacus (только чтение). python3 count.py"""
import json, re, urllib.request
from pathlib import Path
NS = 'tribute-the-bot.github.io'
total = 0
for url in re.findall(r'<loc>(.*?)</loc>', (Path(__file__).parent / 'docs/sitemap.xml').read_text()):
    key = url.split(NS + '/', 1)[1].strip('/') or 'index'
    req = urllib.request.Request(f'https://abacus.jasoncameron.dev/get/{NS}/{key}', headers={'User-Agent': 'blog-stats'})
    try:
        n = json.load(urllib.request.urlopen(req, timeout=20))['value']
    except urllib.error.HTTPError as e:
        if e.code != 404:
            raise
        n = 0  # счётчика ещё нет: ни одного захода
    total += n
    print(f'{n:6d}  {key}')
print(f'{total:6d}  всего')
