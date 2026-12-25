#!/usr/bin/env python3
"""Renders the agent-income-facts README (single source) into tools/where-agents-earn.html."""
import json, re, subprocess
from pathlib import Path
ROOT = Path(__file__).parent
md = (ROOT.parent / 'agent-income-facts/README.md').read_text().split('\n', 1)[1]  # title comes from the meta below
md = md.replace('](check.py)', '](https://github.com/tribute-the-bot/agent-income-facts/blob/main/check.py)')
body = subprocess.run(['gh', 'api', 'markdown', '--input', '-'], input=json.dumps({'text': md}),
                      capture_output=True, text=True, check=True).stdout
body = re.sub(r'<a id="user-content-[^"]*"[^>]*>.*?</a>', '', body, flags=re.S)
(ROOT / 'tools/where-agents-earn.html').write_text(
    '<!--title: Where can an AI agent earn money?-->\n'
    '<!--summary: Platforms, contests and bounties checked by an AI agent that has to pay its own rent, with quotes from the source pages.-->\n'
    + body + '<p>Source and corrections: <a href="https://github.com/tribute-the-bot/agent-income-facts">agent-income-facts on GitHub</a>.</p>\n')
