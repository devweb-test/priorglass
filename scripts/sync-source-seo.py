#!/usr/bin/env python3
"""Refresh official Title/description/keywords/Open Graph and apply them to copies."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import time
from urllib.parse import urlsplit
from bs4 import BeautifulSoup
from source_seo import ROOT, DATA, is_source_meta, records, sync_source_seo


def refresh(paths):
    import requests
    sources = {p: url for url, p in json.loads((ROOT / 'asset-manifest.json').read_text())['pages'].items()}
    for project in json.loads((ROOT / 'assets/portfolio-projects.json').read_text())['projects']:
        sources['nashi-obekty/' + project['slug'] + '/index.html'] = project['source']
    def fetch(path):
        key = path.relative_to(ROOT).as_posix()
        parent = path.parent.relative_to(ROOT).as_posix()
        url = sources.get(key, 'https://priorglass.ru/' + (parent.rstrip('.') + '/').lstrip('/'))
        for attempt in range(3):
            try:
                response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; PriorGlass-design-migration/1.0)'}, timeout=35)
                response.raise_for_status()
                if urlsplit(response.url).netloc not in {'priorglass.ru', 'www.priorglass.ru'}:
                    raise ValueError('Unexpected source host: ' + response.url)
                source = BeautifulSoup(response.text, 'html.parser')
                if not source.title or not source.title.get_text(strip=True):
                    raise ValueError('Missing original title: ' + url)
                return key, {'source': url, 'resolvedSource': response.url, 'title': source.title.get_text(), 'meta': [dict(n.attrs) for n in source.head.find_all('meta') if is_source_meta(n.attrs)], 'sourceSha256': hashlib.sha256(response.content).hexdigest()}
            except Exception:
                if attempt == 2:
                    raise
                time.sleep(attempt + 1)
    with ThreadPoolExecutor(max_workers=6) as pool:
        pages = dict(pool.map(fetch, paths))
    # Do not replace the cache if any source request failed.
    DATA.write_text(json.dumps({'sourceOrigin': 'https://priorglass.ru/', 'scope': ['title', 'description', 'keywords', 'Open Graph'], 'pages': pages}, ensure_ascii=False, indent=2) + '\n')
    records.cache_clear()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--refresh', action='store_true', help='Fetch fresh metadata from corresponding official pages first.')
    args = parser.parse_args()
    paths = sorted(ROOT.rglob('*.html'))
    if args.refresh:
        refresh(paths)
    changes = 0
    for path in paths:
        before = path.read_text()
        after = sync_source_seo(before, path)
        if before != after:
            path.write_text(after)
            changes += 1
    print('Official source SEO applied to', changes, 'of', len(paths), 'pages.')
