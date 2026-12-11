#!/usr/bin/env python3
"""Use the homepage's canonical 'Почему мы?' block wherever it already exists."""
from copy import deepcopy
from pathlib import Path
import hashlib
import os
import re
from urllib.parse import urlsplit

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
SOURCE = BeautifulSoup((ROOT / 'index.html').read_text(), 'html.parser').select_one('#benefits')
VERSION = hashlib.sha256((ROOT / 'assets/shared-interior-blocks.css').read_bytes()).hexdigest()[:12]
changed = count = 0
for path in sorted(ROOT.rglob('*.html')):
    text = path.read_text()
    if 'why_post' not in text and 'id="benefits"' not in text:
        continue
    soup = BeautifulSoup(text, 'html.parser')
    previous = soup.select_one('#benefits,.why_post')
    if not previous:
        continue
    count += 1
    block = deepcopy(SOURCE)
    for node in block.select('[href],[src]'):
        for attr in ['href', 'src']:
            value = node.get(attr)
            if not value:
                continue
            url = urlsplit(value)
            if not url.scheme and not url.netloc and url.path:
                node[attr] = os.path.relpath(ROOT / url.path, path.parent)
    lines = text.splitlines(keepends=True)
    start = sum(map(len, lines[:previous.sourceline - 1])) + previous.sourcepos
    end = text.index('</section>', start) + len('</section>')
    text = text[:start] + str(block) + text[end:]
    if 'interior-page' in soup.body.get('class', []):
        href = os.path.relpath(ROOT / 'assets/shared-interior-blocks.css', path.parent)
        link = '<link rel="stylesheet" href="' + href + '?v=' + VERSION + '"/>'
        if 'assets/shared-interior-blocks.css' not in text:
            text = text.replace('</head>', link + '</head>', 1)
        else:
            text = re.sub(r'(assets/shared-interior-blocks\.css)(?:\?v=[a-f0-9]+)?', lambda m: m[1] + '?v=' + VERSION, text)
    if text != path.read_text():
        path.write_text(text)
        changed += 1
print(f'Canonical benefits checked on {count} pages; updated {changed} pages.')
