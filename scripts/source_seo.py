"""Use page-specific SEO text from the official site without rewriting body markup."""
from functools import lru_cache
from html import escape
import json
from pathlib import Path
import re
from urllib.parse import urljoin
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/source-seo.json'
URL_PROPERTIES = {'og:url', 'og:image', 'og:image:url', 'og:image:secure_url', 'og:video', 'og:video:url', 'og:video:secure_url', 'og:audio', 'og:audio:url', 'og:audio:secure_url'}


@lru_cache(maxsize=1)
def records():
    return json.loads(DATA.read_text())['pages']


def is_source_meta(attrs):
    name = str(attrs.get('name', '')).lower()
    prop = str(attrs.get('property', '')).lower()
    return name in {'description', 'keywords'} or name.startswith('og:') or prop.startswith('og:')


def source_meta(record):
    tags = []
    for original in record['meta']:
        attrs = dict(original)
        key = str(attrs.get('property') or attrs.get('name', '')).lower()
        if key in URL_PROPERTIES and attrs.get('content'):
            # Relative source URLs must still identify the official source on the GitHub copy.
            attrs['content'] = urljoin(record['resolvedSource'], attrs['content'])
        tags.append('<meta ' + ' '.join(escape(k, quote=True) + '="' + escape(str(v), quote=True) + '"' for k, v in attrs.items()) + '/>')
    return ''.join(tags)


def sync_source_seo(html, path):
    key = Path(path).resolve().relative_to(ROOT).as_posix()
    record = records().get(key)
    if record is None:
        raise ValueError('Missing official SEO data for ' + key + '. Run scripts/sync-source-seo.py --refresh before publishing.')
    match = re.search(r'<head\b[^>]*>.*?</head>', html, re.I | re.S)
    if not match:
        raise ValueError('Missing head on ' + key)
    head = match[0]
    def remove_meta(tag):
        node = BeautifulSoup(tag[0], 'html.parser').find('meta')
        return '' if node and is_source_meta(node.attrs) else tag[0]
    head = re.sub(r'<meta\b[^>]*>', remove_meta, head, flags=re.I)
    title = '<title>' + escape(record['title'], quote=False) + '</title>' + source_meta(record)
    head, count = re.subn(r'<title\b[^>]*>.*?</title>', lambda _: title, head, count=1, flags=re.I | re.S)
    if count != 1:
        raise ValueError('Expected one title on ' + key)
    return html[:match.start()] + head + html[match.end():]
