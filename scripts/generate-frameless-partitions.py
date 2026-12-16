#!/usr/bin/env python3
"""Render the original frameless partition page with shared site components."""
from copy import deepcopy
import json
import re

from product_components import (
    ARROW, HOME, PARTITIONS, PROJECTS, ROOT, contacts, e, fragment, icon,
    image, local, projects, table, write_page,
)
from site_layout import breadcrumbs

SLUG = 'steklyannye-peregorodki/bezramnye-steklyannye-peregorodki'
D = json.loads((ROOT / 'assets/frameless-partitions-content.json').read_text())
ZOOM = '<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 5 5M7.5 10.5h6m-3-3v6"/></svg>'


def gallery():
    photos = []
    thumbs = []
    for index, photo in enumerate(D['gallery']):
        photos.append(
            '<a class="frameless-gallery-slide" id="frameless-photo-' + str(index)
            + '" href="../' + e(photo['path']) + '" data-gallery="frameless-illustrations"'
            + ' data-caption="' + e(photo['alt']) + '" aria-label="Увеличить: ' + e(photo['alt'])
            + '"' + (' hidden' if index else '') + '>'
            + image(photo, photo['alt']).replace('loading="lazy"', 'loading="eager" fetchpriority="high"' if index == 0 else 'loading="lazy"')
            + '<span class="frameless-gallery-zoom">' + ZOOM + '</span></a>'
        )
        thumbs.append(
            '<button type="button" class="frameless-gallery-thumb" data-frameless-photo="' + str(index)
            + '" aria-controls="frameless-photo-' + str(index) + '" aria-pressed="' + ('false' if index else 'true')
            + '" aria-label="Показать: ' + e(photo['alt']) + '">' + image(photo, '') + '</button>'
        )
    return '<div class="frameless-gallery" tabindex="0" role="region" aria-label="Изображения безрамных перегородок"><div class="frameless-gallery-stage">' + ''.join(photos) + '</div><div class="frameless-gallery-thumbs" role="group" aria-label="Выбор изображения">' + ''.join(thumbs) + '</div></div>'


def specifications():
    keys = ['layers', 'size', 'sound', 'fill']
    specs = '<dl class="frameless-spec-list">' + ''.join(
        '<div><dt>' + icon(key) + '<span>' + e(row['label']) + '</span></dt><dd>' + e(row['value']) + '</dd></div>'
        for key, row in zip(keys, D['specifications'][:4])
    ) + '</dl>'
    deadline, price = D['specifications'][4:]
    amount, unit = re.split(r'\s+(?=за\s)', price['value'], maxsplit=1)
    return (
        '<div class="frameless-spec-card"><div class="visual-h3">Технические характеристики</div>' + specs
        + '<div class="frameless-offer"><div><span>' + e(deadline['label']) + '</span><div class="frameless-deadline">' + e(deadline['value']) + '</div></div>'
        + '<div><span>Цена за 1 м<sup>2</sup></span><div class="frameless-price"><span>' + e(amount) + '</span> <small>' + e(unit) + '</small></div></div></div>'
        + '<button class="button" type="button" data-inquiry="Заказать безрамные стеклянные перегородки">Заказать' + ARROW + '</button></div>'
    )


hero = (
    '<section class="frameless-hero" aria-labelledby="frameless-title">'
    + breadcrumbs([('../index.html', 'Главная'), ('../steklyannye-peregorodki/index.html', 'Стеклянные перегородки'), ('', D['title'])], True)
    + '<div class="container"><h1 id="frameless-title">Безрамные <span>перегородки</span></h1>'
    + '<div class="frameless-intro partition-copy">' + D['introHtml'] + '</div>'
    + '<div class="frameless-hero-grid">' + gallery() + specifications() + '</div></div></section>'
)

# The timeline is preserved cell-for-cell, including the original units and ranges.
timeline_node = fragment(D['timelineHtml']).table
for tag in timeline_node.select('[style]'):
    del tag['style']
timeline = (
    '<section class="section container frameless-timeline" aria-labelledby="frameless-timeline-title">'
    '<div class="section-head"><div><span class="eyebrow">От проекта до установки</span>'
    '<div class="visual-h2" id="frameless-timeline-title">Сроки проектирования, изготовления и монтажа</div></div></div>'
    + table(str(timeline_node), 'frameless-timeline-title').replace('product-price-table"', 'product-price-table frameless-timeline-table"')
    + '</section>'
)


def editorial(index, section_id, eyebrow, pale=False):
    row = D['sections'][index]
    body = fragment(row['html'])
    for tag in body.select('strong,b'):
        tag.unwrap()
    for tag in body.select('[style]'):
        del tag['style']
    for source_table in body.select('table'):
        source_table.replace_with(fragment(table(str(source_table), section_id + '-title')))
    for img in body.select('img'):
        # Replace the low-resolution watermarked illustration while retaining its caption.
        photo = D['gallery'][2]
        img.replace_with(fragment(
            '<a class="frameless-editorial-photo" href="../' + e(photo['path'])
            + '" data-gallery="frameless-installation" data-caption="' + e(photo['alt'])
            + '" aria-label="Увеличить: ' + e(photo['alt']) + '">' + image(photo, photo['alt']) + '</a>'
        ))
    return (
        '<section class="section' + (' pale-section' if pale else '') + '" id="' + section_id + '"><div class="container">'
        '<div class="partition-editorial"><div><span class="eyebrow">' + e(eyebrow)
        + '</span><h2 id="' + section_id + '-title">' + e(row['title'])
        + '</h2></div><div class="partition-copy">' + str(body) + '</div></div></div></section>'
    )


content = ''.join([
    editorial(0, 'frameless-production', 'Производство'),
    editorial(1, 'frameless-prices', 'Стоимость', True),
    editorial(2, 'frameless-installation', 'Монтаж и обслуживание'),
    editorial(3, 'frameless-reasons', 'От производителя', True),
])
portfolio = fragment(projects(D['projects'], filter_work='partitions'))
for card, slug in zip(portfolio.select('.project-card'), D['projects']):
    row = PROJECTS[slug]
    assert 'partitions' in row['works'], slug
    photo = max(row['photos'], key=lambda p: p['width'] / p['height'])
    card.img.attrs.update(src='../' + photo['path'], width=photo['width'], height=photo['height'], alt=row['title'])
    card.select_one('.project-number').string = 'СТЕКЛЯННЫЕ ПЕРЕГОРОДКИ'

process = deepcopy(PARTITIONS.select_one('#process'))
assert process.select_one('#process-0') and not process.select_one('#process-1,.process-tabs')
questions = deepcopy(PARTITIONS.select_one('#questions'))
questions.select_one('.partition-questions-copy p').string = 'Задайте их нашему специалисту!'
questions.select_one('textarea')['placeholder'] = 'Ваш вопрос о безрамных перегородках, размерах или монтаже'
questions.form['data-subject'] = 'Вопрос о безрамных стеклянных перегородках'
main = (
    hero + timeline + content + '<section class="container frameless-project-contact">'
    + contacts('Безрамные перегородки: изготовление и монтаж') + '</section>' + str(portfolio)
    + str(local(HOME.select_one('#certificates'))) + str(process)
    + str(local(HOME.select_one('#benefits'))) + str(local(HOME.select_one('.clients-section'))) + str(questions)
)
# The common product helpers output links for a one-level page. This page is nested
# two levels deep; rebase its main content once. write_page handles the shared shell.
main = str(local(fragment(main), '../'))
write_page(SLUG, 'frameless-partitions', D['title'], '', main, extra_styles=('frameless-partitions.css',), extra_scripts=('frameless-partitions.js',))
print('Built frameless partitions: original first-screen elements, 4 images, 6 specifications, timeline, 4 source H2 and full copy, 8 real partition projects and shared components.')
