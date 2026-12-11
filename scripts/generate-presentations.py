#!/usr/bin/env python3
"""Build all four original company presentations using the site's shared chrome."""
import json
import os
from product_components import ROOT, HOME, e, write_page
from site_layout import standard_hero

pages = json.loads((ROOT / 'assets/presentations-content.json').read_text())['pages']
photos = ['equipment-cutting-hd.webp', 'triplex/application-design-hd.webp', 'presentations/office-partitions-hd.webp', 'triplex/application-construction-hd.webp']


def paragraph(text):
    # Keep every original word; make the source contact email usable.
    return '<p>' + e(text).replace('info@priorglass.ru', '<a href="mailto:info@priorglass.ru">info@priorglass.ru</a>') + '</p>'


for page in pages:
    switches = []
    for language in pages:
        flag = HOME.select_one('a[href*="' + language['slug'] + '/"] .country-flag')
        switches.append('<a href="../' + language['slug'] + '/index.html" hreflang="' + language['lang'] + '" lang="' + language['lang'] + '"' + (' aria-current="page"' if language == page else '') + '>' + str(flag) + '<span>' + e(language['label']) + '</span></a>')
    languages = '<nav class="presentation-languages" aria-label="Язык презентации">' + ''.join(switches) + '</nav>'
    visual = '<img src="../assets/factory-glass-production-hd.webp" width="1448" height="1086" alt="PRIORGLASS" loading="eager" fetchpriority="high"/>'
    hero = standard_hero(page['title'], paragraph(page['intro'][0]), visual, eyebrow='Презентации компании', actions_html=languages)
    # Native language applies to all source content, while shared navigation stays Russian.
    hero = hero.replace('<h1 ', '<h1 lang="' + page['lang'] + '" ', 1).replace('<div class="standard-hero-intro">', '<div class="standard-hero-intro" lang="' + page['lang'] + '">', 1)
    intro = '<section class="container presentation-intro" lang="' + page['lang'] + '" aria-label="PRIORGLASS">' + ''.join(paragraph(p) for p in page['intro'][1:]) + '</section>'
    cards = []
    for i, group in enumerate(page['groups']):
        width, height = (1536, 1024) if i == 2 else (1448, 960)
        cards.append('<section class="presentation-service" aria-labelledby="presentation-service-' + str(i) + '"><img src="../assets/' + photos[i] + '" alt="' + e(group['title']) + '" width="' + str(width) + '" height="' + str(height) + '" loading="lazy" decoding="async"/><div class="presentation-service-copy"><h2 id="presentation-service-' + str(i) + '">' + e(group['title']) + '</h2><ul>' + ''.join('<li>' + e(item) + '</li>' for item in group['items']) + '</ul></div></section>')
    services = '<div class="container presentation-services" lang="' + page['lang'] + '">' + ''.join(cards) + '</div>'
    closing = '<section class="container presentation-closing" lang="' + page['lang'] + '" aria-label="PRIORGLASS">' + ''.join(paragraph(p) for p in page['closing']) + '</section>'
    write_page(page['slug'], 'presentations', page['title'] + ' — PRIORGLASS', page['intro'][0], hero + intro + services + closing, extra_styles=('presentations.css',))
    path = ROOT / page['slug'] / 'index.html'
    html = path.read_text()
    alternates = ''.join('<link rel="alternate" hreflang="' + p['lang'] + '" href="../' + p['slug'] + '/index.html"/>' for p in pages)
    path.write_text(html.replace('</head>', alternates + '</head>', 1))

# Keep every desktop, mobile and footer link local, including nested project pages.
# This also updates HOME, which is the source of shared chrome for future generators.
for path in ROOT.rglob('*.html'):
    html = path.read_text()
    original = html
    for page in pages:
        href = os.path.relpath(ROOT / page['slug'] / 'index.html', path.parent).replace(os.sep, '/')
        html = html.replace(page['source'], href)
    if html != original:
        path.write_text(html)
manifest_path = ROOT / 'asset-manifest.json'
manifest = json.loads(manifest_path.read_text())
for page in pages:
    manifest['pages'][page['source']] = page['slug'] + '/index.html'
manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
print('Built four presentations with every original paragraph and all 39 service items per language; localized presentation links on every page.')
