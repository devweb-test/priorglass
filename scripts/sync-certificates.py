#!/usr/bin/env python3
"""Share the homepage certificate component while retaining portfolio documents."""
from copy import deepcopy
from pathlib import Path
from urllib.parse import urlsplit
import hashlib
import os
import re

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]


def local_url(value, source, destination):
    url = urlsplit(value)
    if not value or url.scheme or url.netloc or value.startswith(('#', '/')):
        return value
    target = (source / url.path).resolve()
    return (os.path.relpath(target, destination)
            + ('?' + url.query if url.query else '')
            + ('#' + url.fragment if url.fragment else ''))


def sync_certificates():
    home = BeautifulSoup((ROOT / 'index.html').read_text(), 'html.parser')
    source = home.select_one('#certificates')
    for heading in source.select('h2,h3,.visual-h2,.visual-h3'):
        heading['class'] = list(dict.fromkeys(heading.get('class', []) + ['document-heading']))
    source.select_one('.eyebrow')['class'] = ['eyebrow', 'document-eyebrow']
    versions = {name: hashlib.sha256((ROOT / 'assets' / name).read_bytes()).hexdigest()[:12]
                for name in ['home-enhancements.css', 'portfolio.css', 'interior-redesign.js']}
    sections = changed = archive_count = 0
    for path in sorted(ROOT.rglob('*.html')):
        text = path.read_text()
        soup = BeautifulSoup(text, 'html.parser')
        previous = soup.select_one('#main #certificates, #main .project-certificates')
        if previous:
            sections += 1
            section = deepcopy(source)
            for node in section.select('[href],[src]'):
                for attr in ['href', 'src']:
                    if node.has_attr(attr):
                        node[attr] = local_url(node[attr], ROOT, path.parent)
            # Keep the original documents, captions and deep link of project pages.
            archives = previous.select('.project-certificate, [data-archived-certificate] .document-open')
            if archives:
                intro = previous.select_one('.project-certificates-intro, .document-intro')
                if intro:
                    section.select_one('.document-intro').string = intro.get_text(' ', strip=True)
                heading = previous.select_one('h2[id]')
                if heading:
                    section.h2['id'] = heading['id']
                    section['aria-labelledby'] = heading['id']
            for original in archives:
                title = original.get('data-caption') or original.img.get('alt', '')
                card = BeautifulSoup('<article class="document-card" data-archived-certificate=""><a class="document-open" data-gallery="certificates"><span class="document-preview"></span><div class="document-caption"><div class="document-details"><div class="document-heading visual-h3"></div><span class="document-kind">Документ из портфолио</span></div></div></a></article>', 'html.parser').article
                link = card.a
                link['href'] = original['href']
                link['data-caption'] = title
                link['aria-label'] = 'Увеличить: ' + title
                card.select_one('.visual-h3').string = title
                card.select_one('.document-preview').append(deepcopy(original.img))
                card.select_one('.document-caption').append(deepcopy(source.select_one('.document-caption>.icon')))
                section.select_one('.document-track').append(card)
                archive_count += 1
            start = sum(map(len, text.splitlines(keepends=True)[:previous.sourceline - 1])) + previous.sourcepos
            end = text.index('</section>', start) + len('</section>')
            assert str(BeautifulSoup(text[start:end], 'html.parser').section) == str(previous), path
            text = text[:start] + str(section) + text[end:]
        for name, version in versions.items():
            pattern = r'((?:href|src)="[^"\n]*assets/' + re.escape(name) + r')(?:\?v=[a-f0-9]+)?(")'
            text = re.sub(pattern, lambda m: m[1] + '?v=' + version + m[2], text)
        if text != path.read_text():
            path.write_text(text)
            changed += 1
    print(f'Shared certificates synchronized on {sections} pages; retained {archive_count} portfolio documents; updated {changed} HTML files.')


if __name__ == '__main__':
    sync_certificates()
