"""Keep imported company URLs and shared footer links local at every depth."""
import os
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
COMPANY_SLUGS = ('dostavka', 'partneram', 'o-nas/proizvodstvo', 'o-nas/sertifikaty', 'o-nas/otzyvy-o-kompanii', 'o-nas/vakansii', 'stat-i', 'prozrachnoe-steklo', 'steklo', 'prozrachnoe-steklo/steklo-optom', 'proizvodstvo-izdelij-iz-stekla', 'ofisnye-peregorodki')
COMPANY_SLUGS += ('steklyannye-peregorodki/bezramnye-steklyannye-peregorodki',)
PARTITION_DETAIL_SLUGS = (
    'steklyannye-peregorodki/karkasnye-peregorodki',
    'steklyannye-peregorodki/mezhkomnatnyie-dlya-zonirovaniya-v-kvartire',
    'steklyannye-peregorodki/mobilnye-peregorodki',
    'steklyannye-peregorodki/protivopozharnye-peregorodki-i-dveri',
    'razdvizhnye-peregorodki-i-dveri',
    'steklyannye-peregorodki/sdvizhnye-peregorodki',
    'steklyannye-ograzhdeniya',
    'steklyannye-peregorodki/peregorodki-iz-zakalennogo-stekla',
    'steklyannye-peregorodki/santekhnicheskie-peregorodki',
    'steklyannye-peregorodki/transformiruemye-peregorodki',
    'steklyannye-peregorodki/steklyannye-peregorodki-dlya-magazinov',
    'steklyannye-peregorodki/dekorativnye-steklyannye-peregorodki',
    'steklyannye-peregorodki/steklyannye-peregorodki-v-studii',
    'steklyannye-peregorodki/steklyannye-peregorodki-dlya-sauny',
    'steklyannye-peregorodki/steklyannye-peregorodki-v-dome',
    'steklyannye-peregorodki/steklyannye-peregorodki-dlya-garderobnoj',
    'steklyannye-peregorodki/steklyannye-peregorodki-loft',
    'steklyannye-peregorodki/matovye-steklyannye-peregorodki',
)
PARTITION_DETAIL_SLUGS += (
    'steklyannye-peregorodki/tselnosteklyannye-peregorodki',
    'steklyannye-peregorodki/ofisnye/razdvizhnye-ofisnye-peregorodki',
    'steklyannye-peregorodki/ofisnye/peregorodki-ofisnye-shumostojkie',
    'steklyannye-peregorodki/ofisnye/ofisnye-peregorodki-s-zhalyuzi',
    'steklyannye-peregorodki/ofisnye/statsionarnye-ofisnye-peregorodki',
    'steklyannye-peregorodki/ofisnye/alyuminievye-ofisnye-peregorodki',
    'steklyannye-peregorodki/ofisnye/peregorodki-open-space',
)
COMPANY_SLUGS += PARTITION_DETAIL_SLUGS
COMPANY_SLUGS += ('riflenoe-steklo',)
COMPANY_SLUGS += ('osteklenie-zdanij/alyuminievoe-osteklenie',)
GLASS_MATERIAL_SLUGS = tuple(page['slug'] for page in json.loads((ROOT / 'assets/glass-materials-content.json').read_text())['pages'])
COMPANY_SLUGS += GLASS_MATERIAL_SLUGS
GLASS_THICKNESS_SLUGS = tuple('prozrachnoe-steklo/' + slug for slug in ('steklo-2-mm', 'steklo-3-mm', 'steklo-4mm', 'steklo-5mm', 'steklo-6mm', 'steklo-8mm', 'steklo-10mm', 'steklo-12-mm', 'steklo-15-mm', 'steklo-19-mm'))
FOOTER_ANCHORS = {'factory': 'o-nas/proizvodstvo', 'certificates': 'o-nas/sertifikaty', 'reviews': 'o-nas/otzyvy-o-kompanii', 'articles': 'stat-i'}
LOCAL_PAGE_ALIASES = {'steklyannye-peregorodki/ofisnye': 'ofisnye-peregorodki'}
LOCAL_PAGE_ALIASES.update({
    'mobilnye-peregorodki/peregorodki-open-space': 'steklyannye-peregorodki/ofisnye/peregorodki-open-space',
    'karkasnye-peregorodki': 'steklyannye-peregorodki/karkasnye-peregorodki',
    'mobilnye-peregorodki': 'steklyannye-peregorodki/mobilnye-peregorodki',
    'santekhnicheskie-peregorodki': 'steklyannye-peregorodki/santekhnicheskie-peregorodki',
    'protivopozharnye-peregorodki-i-dveri': 'steklyannye-peregorodki/protivopozharnye-peregorodki-i-dveri',
    'peregorodki-iz-stekla': 'steklyannye-peregorodki',
})


def company_links(html, path):
    path = Path(path)
    header_start = html.find('<header')
    header_end = html.find('</header>', header_start) + len('</header>')
    if header_start >= 0 and header_end >= len('</header>'):
        header = html[header_start:header_end]
        if not re.search(r'>\s*Рифл[её]ное стекло\s*</a>', header):
            href = os.path.relpath(ROOT / 'riflenoe-steklo/index.html', path.parent).replace(os.sep, '/')
            item = '<li class="nav-item"><div class="nav-row"><a href="' + href + '">Рифлёное стекло</a></div></li>'
            header = re.sub(r'(>Прозрачное стекло</a></div></li>)', lambda m: m[0] + item, header)
            html = html[:header_start] + header + html[header_end:]
            header_end = header_start + len(header)
        href = os.path.relpath(ROOT / 'stoimost-izdelij-s-montazhom/index.html', path.parent).replace(os.sep, '/')
        header = html[header_start:header_end].replace('href="https://priorglass.ru/fasadnoe-osteklenie-zdanij/">Фасадное остекление зданий</a>', 'href="' + href + '">Стоимость изделий с монтажом</a>')
        html = html[:header_start] + header + html[header_end:]
    targets = [(slug, slug) for slug in COMPANY_SLUGS + GLASS_THICKNESS_SLUGS] + list(LOCAL_PAGE_ALIASES.items())
    for slug, target in targets:
        href = os.path.relpath(ROOT / target / 'index.html', path.parent).replace(os.sep, '/')
        pattern = r'(?P<prefix>\bhref=["\'])(?:https?://(?:www\.)?priorglass\.ru)?/' + re.escape(slug) + r'/(?:index\.html)?(?=[#?"\'])'
        html = re.sub(pattern, lambda m: m['prefix'] + href, html)
    # Generic "Glass" category links point to the broad catalogue; links labelled
    # "Transparent glass" continue to identify that specific material.
    def glass_category(match):
        url = urlsplit(match['url'])
        if not url.scheme and not url.netloc and (path.parent / url.path).resolve() == ROOT / 'prozrachnoe-steklo/index.html':
            href = os.path.relpath(ROOT / 'steklo/index.html', path.parent).replace(os.sep, '/')
            return match['prefix'] + match['quote'] + href + match['quote'] + match['suffix']
        return match[0]
    html = re.sub(r'(?P<prefix><a\b[^>]*\bhref=)(?P<quote>["\x27])(?P<url>[^"\x27]+)(?P=quote)(?P<suffix>[^>]*>\s*Стекло\s*(?:<svg\b[^>]*>[\s\S]*?</svg>\s*)?</a>)', glass_category, html)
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
