#!/usr/bin/env python3
"""Remove heading semantics from selected cards, shared footer and dialogs.

Visual classes retain the original selectors' specificity through :is/:where.
Run after importing pages or changing shared styles. Requires beautifulsoup4.
"""
from copy import deepcopy
from pathlib import Path
import hashlib
import re

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
STYLES = ['home.css', 'home-bright.css', 'home-enhancements.css', 'home-header.css',
          'partitions.css', 'portfolio.css', 'interior-redesign.css']
SCOPES = ['#partition-prices', '#certificates', '#projects', '#reviews',
          '#partition-advantages', '#process', '#benefits', '#partition-applications',
          '.not_montazh']
TARGETS = ','.join(scope + ' h3' for scope in SCOPES) + ',footer.site-footer h3,footer .footer-project h2,#inquiry-title,#mail-title,#document-viewer-title,#video-title'
ALIASES = {'h2': ':is(h2,:where(.visual-h2))',
           'h3': ':is(h3,:where(.visual-h3))',
           'div': 'div:not(:where(.visual-h2,.visual-h3))'}


def selector_aliases(selector):
    result = []
    i = 0
    while i < len(selector):
        existing = next((alias for alias in ALIASES.values() if selector.startswith(alias, i)), None)
        if existing:
            result.append(existing)
            i += len(existing)
            continue
        if selector.startswith('/*', i):
            end = selector.find('*/', i + 2)
            end = len(selector) if end < 0 else end + 2
            result.append(selector[i:end])
            i = end
            continue
        if selector[i] in '\"\'[':
            start = i
            delimiter = ']' if selector[i] == '[' else selector[i]
            i += 1
            quote = None
            while i < len(selector):
                char = selector[i]
                if char == '\\':
                    i += 2
                    continue
                if delimiter == ']' and char in '\"\'':
                    quote = None if quote == char else char if quote is None else quote
                if char == delimiter and quote is None:
                    i += 1
                    break
                i += 1
            result.append(selector[start:i])
            continue
        match = re.match(r'[A-Za-z_-][A-Za-z0-9_-]*', selector[i:])
        if match:
            word = match[0]
            previous = selector[i - 1] if i else ''
            replacement = ALIASES.get(word) if previous not in ['.', '#', ':'] else None
            result.append(replacement or word)
            i += len(word)
        else:
            result.append(selector[i])
            i += 1
    return ''.join(result)


def style_aliases(text):
    def rule(match):
        prelude = match[1]
        meaningful = re.sub(r'/\*.*?\*/', '', prelude, flags=re.S).lstrip()
        return (prelude if meaningful.startswith('@') else selector_aliases(prelude)) + '{'
    return re.sub(r'([^{}]+)\{', rule, text)


def sync_headings():
    for name in STYLES:
        path = ROOT / 'assets' / name
        original = path.read_text()
        updated = style_aliases(original)
        assert style_aliases(updated) == updated, name
        if updated != original:
            path.write_text(updated)
    versions = {name: hashlib.sha256((ROOT / 'assets' / name).read_bytes()).hexdigest()[:12]
                for name in STYLES}
    converted = changed = 0
    for path in sorted(ROOT.rglob('*.html')):
        text = path.read_text()
        soup = BeautifulSoup(text, 'html.parser')
        lines = text.splitlines(keepends=True)
        edits = []
        for heading in soup.select(TARGETS):
            if heading.name not in ['h2', 'h3']:
                continue
            tag = heading.name
            node = deepcopy(heading)
            node.name = 'div'
            node['class'] = list(dict.fromkeys(node.get('class', []) + ['visual-' + tag]))
            start = sum(map(len, lines[:heading.sourceline - 1])) + heading.sourcepos
            opening_end = text.index('>', start) + 1
            closing_start = text.index('</' + tag + '>', opening_end)
            edits.append((start, opening_end, str(node).split('>', 1)[0] + '>'))
            edits.append((closing_start, closing_start + len(tag) + 3, '</div>'))
            converted += 1
        for start, end, replacement in sorted(edits, reverse=True):
            text = text[:start] + replacement + text[end:]
        for name, version in versions.items():
            text = re.sub(r'(assets/' + re.escape(name) + r')(?:\?v=[a-f0-9]+)?',
                          lambda m: m[1] + '?v=' + version, text)
        if text != path.read_text():
            path.write_text(text)
            changed += 1
    print(f'Converted {converted} decorative headings to div; updated {changed} pages.')


if __name__ == '__main__':
    sync_headings()
