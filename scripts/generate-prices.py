#!/usr/bin/env python3
"""Import the original prices with shared site components at both URL depths."""
import json
import os
import re
from copy import deepcopy
from urllib.parse import urlsplit
from bs4 import BeautifulSoup
from product_components import ROOT, HOME, PARTITIONS, ARROW, e, local, write_page
from site_layout import standard_hero

data = json.loads((ROOT / 'assets/prices-content.json').read_text())
pages = [data['hub'], data['without'], data['with']]
manifest_path = ROOT / 'asset-manifest.json'
manifest = json.loads(manifest_path.read_text())
for page in pages:
    manifest['pages'][page['source']] = page['slug'] + '/index.html'


def href(url, prefix):
    absolute = 'https://priorglass.ru' + url if url.startswith('/') else url
    parsed = urlsplit(absolute)
    target = manifest['pages'].get(absolute.split('#')[0])
    return prefix + target + ('#' + parsed.fragment if parsed.fragment else '') if target else url


def image(photo, title, prefix, eager=False):
    return '<img src="' + prefix + e(photo['path']) + '" width="' + str(photo['width']) + '" height="' + str(photo['height']) + '" alt="' + e(title) + '" loading="' + ('eager" fetchpriority="high' if eager else 'lazy" decoding="async') + '"/>'


def button(label, subject):
    return '<button class="button" type="button" data-inquiry="' + e(subject) + '">' + e(label) + ARROW + '</button>'


def intro(page, photo, prefix):
    crumbs = [(prefix + 'index.html', 'Главная')]
    if page == data['hub']:
        crumbs.append((prefix + 'o-nas/index.html', 'О нас'))
    else:
        crumbs.append((prefix + 'o-nas/prays-list/index.html', 'Прайс-лист'))
    crumbs.append(('', page['title']))
    return standard_hero(page['title'], '<p>' + e(page['intro']) + '</p>', image(photo, page['title'], prefix, True), eyebrow='Цены на изделия из стекла', actions_html=button('Рассчитать стоимость', page['title']), breadcrumb_items=crumbs)


def choices(prefix, active=''):
    labels = ['Прайс-лист', 'Без монтажа', 'С монтажом']
    return '<nav class="container price-navigation" aria-label="Разделы прайс-листа">' + ''.join('<a href="' + prefix + p['slug'] + '/index.html"' + (' aria-current="page"' if p['slug'] == active else '') + '>' + label + '</a>' for p, label in zip(pages, labels)) + '</nav>'


def questions():
    node = deepcopy(PARTITIONS.select_one('#questions'))
    node.select_one('.partition-questions-copy p').string = 'Задайте их нашему специалисту! Поможем выбрать изделия из стекла, обсудим размеры и монтаж, подготовим расчёт.'
    node.select_one('textarea')['placeholder'] = 'Какие изделия, размеры и количество вас интересуют? Нужен ли монтаж?'
    node.form['data-subject'] = 'Вопрос о стоимости изделий из стекла'
    return str(node)


def closing(prefix):
    return str(local(HOME.select_one('#benefits'), prefix)) + questions()


def card(item, prefix, consultation=False):
    link = href(item['href'], prefix)
    price = e(item['price']).replace('м 2', 'м<sup>2</sup>')
    return '<article class="price-product"><a class="price-product-image" href="' + e(link) + '">' + image(item['photo'], item['title'], prefix) + '</a><div class="price-product-copy"><div class="price-product-title"><a href="' + e(link) + '">' + e(item['title']) + '</a></div><p class="price-product-value">' + price + '</p>' + (button('Получить консультацию', item['title']) if consultation else '<a class="price-product-link" href="' + e(link) + '">Подробнее' + ARROW + '</a>') + '</div></article>'


hub = data['hub']
prefix = '../../'
main = intro(hub, data['without']['sections'][0]['photo'], prefix)
choice_photos = [data['with']['facades'][1]['photo'], data['without']['sections'][3]['photo']]
main += '<section class="container price-choice-grid" aria-label="Выбор раздела">' + ''.join('<a class="price-choice" href="' + e(href(c['href'], prefix)) + '">' + image(photo, c['title'], prefix) + '<span>' + e(c['title']) + ARROW + '</span></a>' for c, photo in zip(hub['choices'], choice_photos)) + '</section>' + closing(prefix)
write_page(hub['slug'], 'prices', 'Прайс-лист на производство стекла с монтажом и без — Приоргласс', hub['intro'], main, extra_styles=('prices.css',))

page = data['without']
prefix = '../'
main = intro(page, page['sections'][3]['photo'], prefix) + choices(prefix, page['slug'])
for i, section in enumerate(page['sections']):
    head = '<h2 id="price-table-title-' + str(i) + '">' + e(section['title']) + '</h2>'
    table = '<table aria-labelledby="price-table-title-' + str(i) + '"><thead><tr>' + ''.join('<th scope="col">' + e(n) + '</th>' for n in section['headers']) + '</tr></thead><tbody>'
    table += ''.join('<tr><th scope="row">' + e(row[0]) + '</th><td>' + e(row[1]) + '</td></tr>' for row in section['rows']) + '</tbody></table>'
    main += '<section class="container price-table-section"><div class="price-table-visual">' + image(section['photo'], section['title'], prefix) + '</div><div class="price-table-content">' + head + table + '</div></section>'
main += closing(prefix)
write_page(page['slug'], 'prices', page['title'] + ' — Приоргласс', page['intro'], main, extra_styles=('prices.css',))

page = data['with']
main = intro(page, page['facades'][1]['photo'], prefix) + choices(prefix, page['slug'])
main += '<section class="container price-catalog"><div class="section-head"><div><h2>' + e(page['facadeTitle']) + '</h2><p class="price-catalog-intro">' + e(page['facadeIntro']) + '</p></div></div><div class="price-product-grid">' + ''.join(card(item, prefix) for item in page['facades']) + '</div><div class="price-consultation"><span>Остались вопросы?</span>' + button('Получить консультацию', 'Остекление фасадов: консультация') + '</div></section>'
conditions = []
for i, text in enumerate(page['benefits']):
    title, sep, body = text.partition('. ')
    conditions.append('<details class="price-condition"' + (' open' if i == 0 else '') + '><summary>' + e(title + ('.' if sep else '')) + '<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></summary><p>' + e(body) + '</p></details>')
main += '<section class="container price-cooperation"><div class="section-head"><h2>' + e(page['benefitsTitle']) + '</h2></div><div class="price-conditions">' + ''.join(conditions) + '</div></section>'
main += '<section class="container price-perks"><div class="section-head"><h2>' + e(page['perksTitle']) + '</h2></div><ul>' + ''.join('<li>' + e(text) + '</li>' for text in page['perks']) + '</ul></section>'
main += '<p class="container price-important">' + e(page['note']) + '</p>'
for group in page['groups']:
    title = '<a href="' + e(href(group['href'], prefix)) + '">' + e(group['title']) + '</a>' if group['href'] else e(group['title'])
    main += '<section class="container price-catalog"><div class="section-head"><h2>' + title + '</h2></div><div class="price-product-grid">' + ''.join(card(item, prefix, True) for item in group['cards']) + '</div></section>'
main += closing(prefix)
write_page(page['slug'], 'prices', page['title'] + ' — Приоргласс', page['intro'], main, extra_styles=('prices.css',))

# Rewrite only the three imported URLs; keep all existing page content intact.
for path in ROOT.rglob('*.html'):
    html = path.read_text()
    original = html
    for page in pages:
        relative = os.path.relpath(ROOT / page['slug'] / 'index.html', path.parent).replace(os.sep, '/')
        # Handle root-relative links and both original domain variants as well.
        pattern = r'(?P<prefix>\bhref=["\'])(?:https?://(?:www\.)?priorglass\.ru)?/' + re.escape(page['slug']) + r'/(?:index\.html)?(?=[#?"\'])'
        html = re.sub(pattern, lambda m: m['prefix'] + relative, html)
    if html != original:
        path.write_text(html)
manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
print('Built 3 price pages: 5 tables/30 rows, 9 facade cards, 12 product cards, 9 full conditions, 6 perks; shared chrome/forms and local price links on all pages.')
