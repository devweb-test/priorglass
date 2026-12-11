#!/usr/bin/env python3
"""Keep the Contacts icon and header stylesheet version shared across pages."""
from copy import deepcopy
from pathlib import Path
import hashlib
import re

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
ICON = '<svg aria-hidden="true" focusable="false" class="icon menu-contacts-icon" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="2.5" y="4" width="19" height="16" rx="2"/><circle cx="8.5" cy="9.5" r="2"/><path d="M5.5 17v-1a3 3 0 0 1 6 0v1M14 8.5h4M14 12h4m-4 3.5h3"/></svg>'


def sync_menu():
    version = hashlib.sha256((ROOT / 'assets/home-header.css').read_bytes()).hexdigest()[:12]
    changed = links = 0
    for path in sorted(ROOT.rglob('*.html')):
        text = path.read_text()
        soup = BeautifulSoup(text, 'html.parser')
        edits = []
        lines = text.splitlines(keepends=True)
        for anchor in soup.select('header nav a[href]'):
            if anchor.get_text(' ', strip=True) != 'Контакты':
                continue
            links += 1
            if anchor.select_one('.menu-contacts-icon'):
                continue
            node = deepcopy(anchor)
            node['class'] = list(dict.fromkeys(node.get('class', []) + ['menu-contacts-link']))
            node.insert(0, BeautifulSoup(ICON, 'html.parser').svg)
            start = sum(map(len, lines[:anchor.sourceline - 1])) + anchor.sourcepos
            end = text.index('</a>', start) + len('</a>')
            assert str(BeautifulSoup(text[start:end], 'html.parser').a) == str(anchor), path
            edits.append((start, end, str(node)))
        for start, end, replacement in sorted(edits, reverse=True):
            text = text[:start] + replacement + text[end:]
        text = re.sub(r'(assets/home-header\.css)(?:\?v=[a-f0-9]+)?',
                      lambda m: m[1] + '?v=' + version, text)
        if text != path.read_text():
            path.write_text(text)
            changed += 1
    print(f'Contacts icons synchronized on {links} desktop/mobile links; updated {changed} pages.')


if __name__ == '__main__':
    sync_menu()
