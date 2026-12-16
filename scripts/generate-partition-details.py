#!/usr/bin/env python3
"""Render partition pages in the approved frameless detail template."""
from copy import deepcopy
import json
from pathlib import Path
import re
from urllib.parse import urljoin, urlsplit

from product_components import (
    ARROW, HOME, PARTITIONS, PROJECTS, ROOT, contacts, e, fragment, icon,
    image, local, projects, table, write_page,
)
from site_layout import breadcrumbs
from site_links import LOCAL_PAGE_ALIASES

DATA = json.loads((ROOT / 'assets/partition-details-content.json').read_text())
VIEWS = json.loads((ROOT / 'assets/partition-details-visuals.json').read_text())
PAGES = json.loads((ROOT / 'asset-manifest.json').read_text())['pages']
PAGES.update({p['source']: 'nashi-obekty/' + p['slug'] + '/index.html' for p in PROJECTS.values()})
ZOOM = '<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 5 5M7.5 10.5h6m-3-3v6"/></svg>'


def copy_html(html, page):
    """Change markup and local resources, preserving every word of source copy."""
    node = fragment(html)
    for tag in node.select('strong,b'):
        tag.unwrap()
    for tag in node.select('[style],[class],[id]'):
        for attr in ['style', 'class', 'id']:
            tag.attrs.pop(attr, None)
    for title in node.select('h3,h4'):
        title.name = 'div'
        title['class'] = ['visual-h3', 'partition-detail-subtitle']
    for anchor in node.select('a[href]'):
        if anchor.find('img'):
            continue
        value = anchor['href']
        url = urlsplit(urljoin(page['resolvedSource'], value))
        if url.hostname in {'priorglass.ru', 'www.priorglass.ru'}:
            source = 'https://priorglass.ru/' + url.path.strip('/') + '/'
            if url.path == '/':
                source = 'https://priorglass.ru/'
            target = PAGES.get(source)
            if not target and url.path.strip('/') in LOCAL_PAGE_ALIASES:
                target = LOCAL_PAGE_ALIASES[url.path.strip('/')] + '/index.html'
            if target:
                anchor['href'] = '../' + target + ('?' + url.query if url.query else '') + ('#' + url.fragment if url.fragment else '')
            elif not value.startswith('#'):
                anchor['href'] = urljoin(page['resolvedSource'], value)
    for source_table in list(node.select('table')):
        source_table.replace_with(fragment(table(str(source_table), 'detail-section-' + str(page['_section']) + '-title')))
    for img in list(node.select('img')):
        img.attrs.pop('data-original-image', None)
        img['loading'] = 'lazy'
        img['decoding'] = 'async'
        anchor = img.parent if img.parent.name == 'a' else None
        if not anchor:
            anchor = node.new_tag('a')
            img.wrap(anchor)
        anchor.attrs.update({'href': img['src'], 'class': ['partition-detail-photo'],
                             'style': '--photo-width:' + str(int(img['width'])) + 'px',
                             'data-gallery': 'partition-detail-copy',
                             'data-caption': img.get('alt') or page['title'],
                             'aria-label': 'Увеличить: ' + (img.get('alt') or page['title'])})
    # Original photo series stay together and display at their native resolution.
    group = []
    groups = []
    for child in list(node.children):
        if getattr(child, 'name', None) == 'a' and child.find('img'):
            group.append(child)
        elif getattr(child, 'name', None):
            if len(group) > 1:
                groups.append(group)
            group = []
    if len(group) > 1:
        groups.append(group)
    for members in groups:
        wrap = node.new_tag('div', attrs={'class': 'partition-detail-photo-grid'})
        members[0].insert_before(wrap)
        for member in members:
            wrap.append(member.extract())
    return str(node)


def gallery(page, view):
    photos = []
    thumbs = []
    many_photos = len(view['gallery']) > 4
    for index, photo in enumerate(view['gallery']):
        alt = photo.get('alt') or page['title']
        photos.append(
            '<a class="frameless-gallery-slide" id="detail-photo-' + str(index)
            + '" href="../' + e(photo['path']) + '" data-gallery="partition-detail-product"'
            + ' data-caption="' + e(alt) + '" aria-label="Увеличить: ' + e(alt) + '"'
            + (' hidden' if index else '') + '>'
            + image(photo, alt).replace('loading="lazy"', 'loading="eager" fetchpriority="high"' if index == 0 else 'loading="lazy"')
            + '<span class="frameless-gallery-zoom">' + ZOOM + '</span></a>'
        )
        thumbs.append('<button type="button" class="frameless-gallery-thumb"' + (' style="min-height:44px' + (';aspect-ratio:auto' if len(view['gallery']) > 5 else '') + '"' if many_photos else '') + ' data-frameless-photo="' + str(index)
                      + '" aria-controls="detail-photo-' + str(index) + '" aria-pressed="' + ('false' if index else 'true')
                      + '" aria-label="Показать: ' + e(alt) + '">' + image(photo, '') + '</button>')
    columns = ' style="grid-template-columns:repeat(' + str(view.get('galleryColumns', len(thumbs))) + ',minmax(0,1fr))"' if many_photos else ''
    return '<div class="frameless-gallery" tabindex="0" role="region" aria-label="' + e(page['title']) + '"><div class="frameless-gallery-stage">' + ''.join(photos) + '</div>' + ('<div class="frameless-gallery-thumbs"' + columns + ' role="group" aria-label="Выбор изображения">' + ''.join(thumbs) + '</div>' if len(thumbs) > 1 else '') + '</div>'


def specifications(page):
    facts = []
    for row in page['specifications']:
        label = row['label']
        if label.startswith('Цена'):
            price = re.split(r'\s+за\s+', row['value'], maxsplit=1, flags=re.I)[0]
        elif label.startswith('Сроки'):
            deadline = row
        else:
            key = 'size' if 'высота' in label.lower() else 'sound' if 'изоляция' in label.lower() else 'fill' if 'стекла' in label.lower() else 'layers'
            facts.append('<div><dt>' + icon(key) + '<span>' + e(label) + '</span></dt><dd>' + e(row['value']) + '</dd></div>')
    return '<div class="frameless-spec-card"><div class="visual-h3">Технические характеристики</div><dl class="frameless-spec-list">' + ''.join(facts) + '</dl><div class="frameless-offer"><div><span>' + e(deadline['label']) + '</span><div class="frameless-deadline">' + e(deadline['value']) + '</div></div><div><span>Цена за м. кв.</span><div class="frameless-price"><span>' + e(price) + '</span></div></div></div><button class="button" type="button" data-inquiry="' + e('Заказать: ' + page['title']) + '">Заказать' + ARROW + '</button></div>'


def build(page):
    view = VIEWS['pages'][page['slug']]
    page['_section'] = 0
    below_gallery = ('<div class="frameless-intro partition-copy partition-detail-after-gallery" style="margin-top:32px;margin-bottom:0">'
                     + copy_html(page['belowGalleryHtml'], page) + '</div>') if page.get('belowGalleryHtml') else ''
    hero = ('<section class="frameless-hero" aria-labelledby="detail-title">'
            + breadcrumbs([('../index.html', 'Главная'), ('../steklyannye-peregorodki/index.html', 'Стеклянные перегородки'), ('', page['title'])], True)
            + '<div class="container"><h1 class="partition-detail-title" id="detail-title">' + e(page['title']) + '</h1><div class="frameless-intro partition-copy">'
            + copy_html(page['introHtml'], page) + '</div><div class="frameless-hero-grid">' + gallery(page, view) + specifications(page) + '</div>' + below_gallery + '</div></section>')
    timeline = ''
    if page['timelineHtml']:
        timeline_node = fragment(page['timelineHtml']).table
        for tag in timeline_node.select('[style]'):
            del tag['style']
        for th in timeline_node.select('th'):
            th['scope'] = 'col'
        timeline = '<section class="section container frameless-timeline" aria-labelledby="detail-timeline-title"><div class="section-head"><div><span class="eyebrow">От проекта до установки</span><div class="visual-h2" id="detail-timeline-title">Сроки проектирования, изготовления и монтажа</div></div></div>' + table(str(timeline_node), 'detail-timeline-title').replace('product-price-table"', 'product-price-table frameless-timeline-table"') + '</section>'
    content = []
    if page['preambleHtml']:
        content.append('<section class="section container partition-detail-preamble"><div class="partition-copy partition-detail-copy">' + copy_html(page['preambleHtml'], page) + '</div></section>')
    for index, row in enumerate(page['sections'], 1):
        page['_section'] = index
        content.append('<section class="section' + (' pale-section' if index % 2 == 0 else '') + '" id="detail-section-' + str(index) + '"><div class="container"><div class="partition-editorial"><div><h2 id="detail-section-' + str(index) + '-title">' + e(row['title']) + '</h2></div><div class="partition-copy partition-detail-copy">' + copy_html(row['html'], page) + '</div></div></div></section>')
    portfolio = fragment(projects(view['projects'], filter_work=view['projectFilter']))
    for card, slug in zip(portfolio.select('.project-card'), view['projects']):
        row = PROJECTS[slug]
        assert any(work in row['works'] for work in view.get('projectWorks', [view['projectFilter']])), slug
        photo = max(row['photos'], key=lambda p: p['width'] / p['height'])
        card.img.attrs.update(src='../' + photo['path'], width=photo['width'], height=photo['height'], alt=row['title'])
        card.select_one('.project-number').string = view['projectLabel']
    if len(view['projects']) == 1:
        portfolio.select_one('.project-controls').decompose()
    process = deepcopy(PARTITIONS.select_one('#process'))
    assert process.select_one('#process-0') and not process.select_one('#process-1,.process-tabs')
    questions = deepcopy(PARTITIONS.select_one('#questions'))
    questions.select_one('.partition-questions-copy p').string = 'Задайте их нашему специалисту!'
    questions.select_one('textarea')['placeholder'] = 'Ваш вопрос: ' + page['title']
    questions.form['data-subject'] = 'Вопрос: ' + page['title']
    main = (hero + timeline + ''.join(content) + '<section class="container frameless-project-contact">'
            + contacts(page['title'] + ': изготовление и монтаж') + '</section>' + str(portfolio)
            + str(local(HOME.select_one('#certificates'))) + str(process)
            + str(local(HOME.select_one('#benefits'))) + str(local(HOME.select_one('.clients-section'))) + str(questions))
    depth = len(Path(page['slug']).parts)
    if depth > 1:
        main = str(local(fragment(main), '../' * (depth - 1)))
    write_page(page['slug'], 'frameless-partitions', page['title'], '', main,
               extra_styles=('frameless-partitions.css', 'partition-details.css'),
               extra_scripts=('frameless-partitions.js',))
    print('Built:', page['title'], flush=True)


for page in DATA['pages']:
    build(page)
print('Rendered', len(DATA['pages']), 'partition pages without rewriting source copy.')
