#!/usr/bin/env python3
"""Keep the Contacts icon and header stylesheet version shared across pages."""
from copy import deepcopy
from pathlib import Path
import hashlib
import re

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
ICON = '<svg aria-hidden="true" focusable="false" class="icon menu-contacts-icon" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.8"/></svg>'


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
            node = deepcopy(anchor)
            for existing in node.select('.menu-contacts-icon'):
                existing.decompose()
            node['class'] = list(dict.fromkeys(node.get('class', []) + ['menu-contacts-link']))
            node.insert(0, BeautifulSoup(ICON, 'html.parser').svg)
            if str(node) == str(anchor):
                continue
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
