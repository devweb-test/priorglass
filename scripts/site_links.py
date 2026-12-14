"""Keep imported company URLs and shared footer links local at every depth."""
import os
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
COMPANY_SLUGS = ('dostavka', 'partneram', 'o-nas/proizvodstvo', 'o-nas/sertifikaty', 'o-nas/otzyvy-o-kompanii', 'o-nas/vakansii', 'stat-i', 'prozrachnoe-steklo')
FOOTER_ANCHORS = {'factory': 'o-nas/proizvodstvo', 'certificates': 'o-nas/sertifikaty', 'reviews': 'o-nas/otzyvy-o-kompanii', 'articles': 'stat-i'}


def company_links(html, path):
    path = Path(path)
    header_start = html.find('<header')
    header_end = html.find('</header>', header_start) + len('</header>')
    if header_start >= 0 and header_end >= len('</header>'):
        href = os.path.relpath(ROOT / 'stoimost-izdelij-s-montazhom/index.html', path.parent).replace(os.sep, '/')
        header = html[header_start:header_end].replace('href="https://priorglass.ru/fasadnoe-osteklenie-zdanij/">Фасадное остекление зданий</a>', 'href="' + href + '">Стоимость изделий с монтажом</a>')
        html = html[:header_start] + header + html[header_end:]
    for slug in COMPANY_SLUGS:
        href = os.path.relpath(ROOT / slug / 'index.html', path.parent).replace(os.sep, '/')
        pattern = r'(?P<prefix>\bhref=["\'])(?:https?://(?:www\.)?priorglass\.ru)?/' + re.escape(slug) + r'/(?:index\.html)?(?=[#?"\'])'
        html = re.sub(pattern, lambda m: m['prefix'] + href, html)
    footer = html.find('<footer')
    if footer >= 0:
        # Preserve the surrounding markup and quote style without reserializing pages.
        def footer_link(match):
            url = urlsplit(match['url'])
            if url.fragment in FOOTER_ANCHORS and not url.scheme and not url.netloc and (path.parent / url.path).resolve() == ROOT / 'index.html':
                href = os.path.relpath(ROOT / FOOTER_ANCHORS[url.fragment] / 'index.html', path.parent).replace(os.sep, '/')
                return match['prefix'] + href + match['quote']
            return match[0]
        html = html[:footer] + re.sub(r'(?P<prefix>\bhref=(?P<quote>["\']))(?P<url>[^"\']+)(?P=quote)', footer_link, html[footer:])
    return html
