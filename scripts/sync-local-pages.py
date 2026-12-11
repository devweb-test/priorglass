#!/usr/bin/env python3
"""Point tempered-glass links to the local page in HTML and renderable source data."""
from pathlib import Path
from urllib.parse import urlsplit
import json
import hashlib
import os
import re

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'zakalennoe-steklo/index.html'
PATTERN = re.compile(r'(\bhref\s*=\s*)(["\'])([^"\']*)\2', re.I)


def local_url(value, directory):
    url = urlsplit(value)
    if url.hostname not in ['priorglass.ru', 'www.priorglass.ru', None]:
        return value
    if url.path.strip('/') not in ['zakalennoe-steklo', 'zakalennoe-steklo/index.html']:
        return value
    if url.scheme and url.scheme not in ['http', 'https']:
        return value
    return (os.path.relpath(TARGET, directory)
            + ('?' + url.query if url.query else '')
            + ('#' + url.fragment if url.fragment else ''))


def markup(text, directory):
    return PATTERN.sub(lambda m: m[1] + m[2] + local_url(m[3], directory) + m[2], text)


def data_links(value, key=''):
    if isinstance(value, dict):
        return {k: data_links(v, k) for k, v in value.items()}
    if isinstance(value, list):
        return [data_links(v, key) for v in value]
    if isinstance(value, str):
        if key == 'href':
            return local_url(value, ROOT / 'page')
        if '<a ' in value:
            return markup(value, ROOT / 'page')
    return value


if __name__ == '__main__':
    assert TARGET.exists()
    changed = 0
    script_version = hashlib.sha256((ROOT / 'assets/home.js').read_bytes()).hexdigest()[:12]
    for path in sorted(ROOT.rglob('*.html')):
        original = path.read_text()
        updated = markup(original, path.parent)
        updated = re.sub(r'(assets/home\.js)(?:\?v=[a-f0-9]+)?',
                         lambda m: m[1] + '?v=' + script_version, updated)
        if updated != original:
            path.write_text(updated)
            changed += 1
    for name in ['partitions-content.json', 'glazing-content.json', 'units-content.json',
                 'triplex-content.json', 'tempered-content.json', 'contacts-content.json']:
        path = ROOT / 'assets' / name
        original = json.loads(path.read_text())
        updated = data_links(original)
        if updated != original:
            path.write_text(json.dumps(updated, ensure_ascii=False, indent=2) + '\n')
    print(f'Local tempered-glass links synchronized; updated {changed} HTML pages.')
