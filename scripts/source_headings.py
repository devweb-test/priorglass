"""Keep content H2 wording source-backed and UI labels outside the heading outline."""
from functools import lru_cache
from html import escape
import json
from pathlib import Path
import re
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]


@lru_cache(maxsize=1)
def rules():
    return json.loads((ROOT / 'assets/source-headings.json').read_text())


def normalized(text):
    return re.sub(r'\s+', ' ', text).strip()


def sync_source_headings(html, path):
    key = Path(path).resolve().relative_to(ROOT).as_posix()
    data = rules()
    changes = data['pages'].get(key, {})
    labels = set(data['uiLabels'])
    def replace(match):
        text = normalized(BeautifulSoup(match['body'], 'html.parser').get_text(' ', strip=True))
        if text in changes:
            return '<h2' + match['attrs'] + '>' + escape(changes[text]['text'], quote=False) + '</h2>'
        if text in labels:
            attrs = match['attrs']
            class_attr = re.search(r'\bclass\s*=\s*(["\'])(.*?)\1', attrs, re.S)
            if class_attr:
                names = class_attr[2].split()
                if 'visual-h2' not in names:
                    names.append('visual-h2')
                attrs = attrs[:class_attr.start(2)] + ' '.join(names) + attrs[class_attr.end(2):]
            else:
                attrs += ' class="visual-h2"'
            return '<div' + attrs + '>' + match['body'] + '</div>'
        return match[0]
    return re.sub(r'<h2\b(?P<attrs>[^>]*)>(?P<body>.*?)</h2\s*>', replace, html, flags=re.I | re.S)
