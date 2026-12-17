"""Shared standard-page introduction and breadcrumbs for every local page."""
from pathlib import Path
from html import escape
import hashlib
import os
import re
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
STANDARD_SLUGS = {'o-nas', 'kontakty', 'nashi-obekty', 'presentations-en', 'presentation-turkish', 'presentation-deutch', 'presentation_china', 'o-nas/prays-list', 'stoimost-izdelij-bez-montazha', 'stoimost-izdelij-s-montazhom'}
STANDARD_SLUGS.update({'dostavka', 'partneram', 'o-nas/proizvodstvo', 'o-nas/sertifikaty', 'o-nas/otzyvy-o-kompanii', 'o-nas/vakansii'})
STANDARD_SLUGS.update({'stat-i', 'prozrachnoe-steklo', 'prozrachnoe-steklo/steklo-optom', 'proizvodstvo-izdelij-iz-stekla'})
from site_links import GLASS_THICKNESS_SLUGS, GLASS_MATERIAL_SLUGS
STANDARD_SLUGS.update(GLASS_THICKNESS_SLUGS)
STANDARD_SLUGS.update(GLASS_MATERIAL_SLUGS)


def breadcrumbs(items, container=False):
    rows = []
    for i, (href, label) in enumerate(items, 1):
        name = '<span itemprop="name">' + escape(label) + '</span>'
        link = '<a itemprop="item" href="' + escape(href, quote=True) + '">' + name + '</a>' if href else '<span aria-current="page">' + name + '</span>'
        rows.append('<li itemprop="itemListElement" itemscope itemtype="https://schema.org/ListItem">' + link + '<meta itemprop="position" content="' + str(i) + '"/></li>')
    return '<nav class="site-breadcrumbs' + (' container' if container else '') + '" aria-label="Хлебные крошки"><ol itemscope itemtype="https://schema.org/BreadcrumbList">' + ''.join(rows) + '</ol></nav>'


def standard_hero(title, intro_html, visual_html, *, eyebrow, actions_html='', title_id='standard-page-title', breadcrumb_items=None):
    return breadcrumbs(breadcrumb_items or [('../index.html', 'Главная'), ('', title)], True) + '<section class="container standard-hero" aria-labelledby="' + title_id + '"><div class="standard-hero-copy"><span class="eyebrow">' + escape(eyebrow) + '</span><h1 id="' + title_id + '">' + escape(title) + '</h1><div class="standard-hero-intro">' + intro_html + '</div>' + ('<div class="standard-hero-actions">' + actions_html + '</div>' if actions_html else '') + '</div><div class="standard-hero-visual">' + visual_html + '</div></section>'


def sync_page_layout(path):
    """Normalize breadcrumb structure and attach the shared stylesheet last.

    Other page content is kept byte-for-byte, without reserializing the whole HTML.
    """
    path = Path(path)
    text = path.read_text()
    from site_links import company_links
    text = company_links(text, path)
    from source_seo import sync_source_seo
    text = sync_source_seo(text, path)
    from source_headings import sync_source_headings
    text = sync_source_headings(text, path)
    soup = BeautifulSoup(text, 'html.parser')
    old = soup.select_one('.partition-breadcrumbs,.portfolio-breadcrumbs,.breadcrumbs-wrapper')
    if old:
        current = old.select_one('[aria-current=page],.kb_title')
        label = current.get_text(' ', strip=True) if current else soup.h1.get_text(' ', strip=True)
        items = [(a['href'], a.get_text(' ', strip=True)) for a in old.select('a[href]') if a.get_text(' ', strip=True) != label]
        items.append(('', label))
        new = breadcrumbs(items, 'container' in old.get('class', []) or 'breadcrumbs-wrapper' in old.get('class', []))
        lines = text.splitlines(keepends=True)
        start = sum(map(len, lines[:old.sourceline - 1])) + old.sourcepos
        # All existing breadcrumb blocks have one root; use parser depth for nested divs.
        opening = re.compile(r'</?' + old.name + r'\b[^>]*>')
        depth = 0
        for tag in opening.finditer(text, start):
            depth += -1 if tag.group().startswith('</') else 1
            if depth == 0:
                end = tag.end()
                break
        text = text[:start] + new + text[end:]
    relative = path.relative_to(ROOT)
    standard = '/'.join(relative.parts[:-1]) in STANDARD_SLUGS
    if standard:
        body = re.search(r'<body\b[^>]*class=["\']([^"\']*)["\']', text)
        classes = body[1].split()
        if 'standard-page' not in classes:
            text = text[:body.start(1)] + ' '.join(classes + ['standard-page']) + text[body.end(1):]
    text = re.sub(r'<link\b(?=[^>]*href=["\'][^"\']*assets/(?:site-layout|content-lists)\.css(?:\?[^"\']*)?["\'])[^>]*>\s*', '', text)
    styles = ['site-layout.css']
    text_list_selector = ','.join(context + ' ' + tag + suffix for context in ['.company-rich', '.partition-copy', '.long-copy'] for tag in ['ul', 'ol'] for suffix in [':not([class])', '[class=""]'])
    if soup.select_one(text_list_selector):
        styles.append('content-lists.css')
    for name in styles:
        version = hashlib.sha256((ROOT / 'assets' / name).read_bytes()).hexdigest()[:12]
        href = os.path.relpath(ROOT / 'assets' / name, path.parent).replace(os.sep, '/')
        text = text.replace('</head>', '<link rel="stylesheet" href="' + href + '?v=' + version + '"/></head>', 1)
    if text != path.read_text():
        path.write_text(text)
        return True
    return False
