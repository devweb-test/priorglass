#!/usr/bin/env python3
"""Build all ten clear-glass thickness pages from preserved official content."""
from copy import deepcopy
from pathlib import Path
import json
import re
from product_components import ARROW, HOME, PARTITIONS, ROOT, contacts, e, fragment, heading, icon, local, more, write_page
from site_layout import standard_hero

pages = json.loads((ROOT / 'assets/glass-thickness-content.json').read_text())['pages']
visuals = json.loads((ROOT / 'assets/glass-thickness-visuals.json').read_text())
seo = json.loads((ROOT / 'assets/source-seo.json').read_text())['pages']
WEIGHT = '<svg class="icon" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="16" cy="7" r="4"/><path d="M9 12h14l5 16H4Z"/></svg>'


def photo_tag(photo, alt, eager=False):
    return '<img src="../../' + e(photo['path']) + '" width="' + str(photo['width']) + '" height="' + str(photo['height']) + '" alt="' + e(alt) + '" loading="' + ('eager' if eager else 'lazy') + '"' + (' fetchpriority="high"' if eager else '') + ' decoding="async"/>'


def body_html(html, page):
    body = fragment(html)
    for placeholder in body.select('[data-glass-contact]'):
        placeholder.replace_with(fragment(contacts('Расчёт стоимости: ' + page['title'])))
    for table in body.select('table'):
        table['class'] = ['product-price-table']
        table['aria-label'] = 'Цены: ' + page['title']
        for th in table.select('thead th'):
            th['scope'] = 'col'
        for td in table.select('td'):
            if 'менеджер' in td.get_text().lower():
                td['class'] = ['glass-price-request']
        wrap = fragment('<div class="product-price-table-wrap"></div>').div
        table.wrap(wrap)
    for image in body.select('img'):
        key = 'tempered-fragments' if 'steklo-12-mm-2' in image['src'] else 'clear-glass'
        photo = visuals[key]
        alt = image.get('alt') or page['title']
        image.replace_with(fragment('<a class="glass-detail-photo" href="../../' + e(photo['path']) + '" data-gallery="glass-' + str(page['thickness']) + '" data-caption="' + e(alt) + '" aria-label="Увеличить: ' + e(alt) + '">' + photo_tag(photo, alt) + '</a>'))
    for ol in body.select('ol'):
        # Source production stages keep their order and wording, with the shared SVG icon style.
        if ol.li and ol.li.get_text(strip=True).startswith('Плавление'):
            ol['class'] = ['glass-production-steps']
            for li, key in zip(ol.find_all('li', recursive=False), ['fire', 'layers', 'shield', 'cut', 'design']):
                content = ''.join(str(child) for child in li.contents)
                li.clear()
                li.append(fragment('<span class="partition-icon">' + icon(key) + '</span><div class="glass-step-copy">' + content + '</div>'))
    return str(body)


for page in pages:
    n = page['thickness']
    source_seo = seo[page['slug'] + '/index.html']
    kind = 'aquarium-glass' if n in [15, 19] else 'curved-glass' if n == 12 else 'thin-glass' if n <= 4 else 'glass-edges'
    intro_node = fragment(page['leadHtml'])
    for sup in intro_node.select('sup'):
        if sup.get_text(strip=True) == '2':
            sup.replace_with('²')
    intro_text = re.sub(r'\s+', ' ', intro_node.get_text()).strip()
    if len(intro_text) > 320:
        lead = re.split(r'(?<=[.!?])\s+(?=[А-ЯЁA-Z])', intro_text)[0]
        intro = '<p>' + e(lead) + '</p>' + more(page['leadHtml'], 'Подробнее о стекле')
    else:
        intro = page['leadHtml']
    facts = '<ul class="glass-thickness-facts"><li>' + icon('size') + '<span><span class="glass-fact-value">' + str(n) + ' мм</span><small>Толщина стекла</small></span></li><li>' + WEIGHT + '<span><span class="glass-fact-value">' + e(page['weight']) + ' кг/м²</span><small>Вес стекла</small></span></li></ul>'
    actions = '<button class="button" type="button" data-inquiry="Расчёт стоимости: ' + e(page['title']) + '">Рассчитать стоимость' + ARROW + '</button><a class="portfolio-intro-link" href="#glass-content">Подробнее</a>'
    start = standard_hero(page['title'], intro + facts, photo_tag(visuals[kind], page['title'], True), eyebrow='Стекло от производителя', actions_html=actions, breadcrumb_items=[('../../index.html', 'Главная'), ('../index.html', 'Прозрачное стекло'), ('', page['title'])])
    navigation = '<nav class="container glass-thickness-nav" aria-label="Толщина стекла"><span>Толщина стекла</span><div>' + ''.join('<a href="../' + e(Path(other['slug']).name) + '/index.html"' + (' aria-current="page"' if other['thickness'] == n else '') + '>' + str(other['thickness']) + ' мм</a>' for other in pages) + '</div></nav>'
    sections = []
    for i, group in enumerate(page['groups']):
        sections.append('<section class="section glass-content-section' + (' pale-section' if i % 2 else '') + '"' + (' id="glass-content"' if i == 0 else '') + '><div class="container">' + (heading(group['heading']) if group['heading'] else '') + '<div class="partition-copy glass-copy">' + body_html(group['html'], page) + '</div></div></section>')
    if not page['contactStrips']:
        sections.append('<section class="container glass-discuss" aria-label="Обсудим ваш проект">' + contacts('Расчёт стоимости: ' + page['title']) + '</section>')
    why = str(local(HOME.select_one('#benefits'), '../../'))
    # Questions originates one level deep; shift its relative links by one additional level.
    questions = local(PARTITIONS.select_one('#questions'), '../')
    questions.select_one('.partition-questions-copy p').string = 'Задайте их нашему специалисту!'
    questions.select_one('textarea')['placeholder'] = 'Ваш вопрос о стекле ' + str(n) + ' мм, размерах или обработке'
    questions.form['data-subject'] = 'Вопрос: ' + page['title']
    description = next((m.get('content', '') for m in source_seo['meta'] if m.get('name', '').lower() == 'description'), '')
    write_page(page['slug'], 'glass-thickness', source_seo['title'], description, start + navigation + ''.join(sections) + why + str(questions), extra_styles=('glass-thickness.css',))
    print('Built', page['slug'], 'with', len([g for g in page['groups'] if g['heading']]), 'original H2 sections.')
