#!/usr/bin/env python3
"""Synchronize the canonical homepage footer across every static HTML page."""
from pathlib import Path
from urllib.parse import urlsplit
from copy import deepcopy
import os,re,hashlib
from bs4 import BeautifulSoup

ROOT=Path(__file__).resolve().parents[1]
source=BeautifulSoup((ROOT/'index.html').read_text(),'html.parser').select_one('footer.site-footer')
css_version=hashlib.sha256((ROOT/'assets/home-enhancements.css').read_bytes()).hexdigest()[:12]
changed=0
for path in sorted(ROOT.rglob('*.html')):
    if '.git' in path.parts:continue
    footer=deepcopy(source)
    for node in footer.select('[href],[src]'):
        for attr in ['href','src']:
            value=node.get(attr)
            if not value:continue
            url=urlsplit(value)
            if url.scheme or url.netloc or value.startswith('/'):continue
            target=ROOT/(url.path or 'index.html')
            node[attr]=os.path.relpath(target,path.parent)+('?' + url.query if url.query else '')+('#'+url.fragment if url.fragment else '')
    text=path.read_text();start=text.index('<footer class="site-footer">');end=text.index('</footer>',start)+len('</footer>')
    text=text[:start]+str(footer)+text[end:]
    text=re.sub(r'home-enhancements\.css\?v=[a-f0-9]+','home-enhancements.css?v='+css_version,text)
    if text!=path.read_text():path.write_text(text);changed+=1
print(f'Canonical homepage footer synchronized across {changed} pages.')
