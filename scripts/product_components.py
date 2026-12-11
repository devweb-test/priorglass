"""Shared presentation components for the glass unit and triplex pages."""
from copy import deepcopy
from html import escape
from pathlib import Path
import hashlib
import json
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
HOME = BeautifulSoup((ROOT / 'index.html').read_text(), 'html.parser')
PARTITIONS = BeautifulSoup((ROOT / 'steklyannye-peregorodki/index.html').read_text(), 'html.parser')
PROJECTS = {p['slug']: p for p in json.loads((ROOT / 'assets/portfolio-projects.json').read_text())['projects']}
ARROW = str(HOME.select_one('.hero-actions .button .icon'))
PATHS = {
    'layers': '<path d="m16 3 13 7-13 7L3 10Zm-12 13 12 7 12-7M4 23l12 7 12-7"/>',
    'unit': '<path d="M5 4h7v24H5zM20 4h7v24h-7zM12 7h8m-8 18h8M8 9v8m15-8v8"/>',
    'cut': '<path d="M4 5h24v23H4zM7 25 25 7M7 10l3-3m12 18 3-3M20 3l9 9"/>',
    'frame': '<rect x="4" y="4" width="24" height="24" rx="2"/><path d="M4 13h24M16 4v24M21 19v4M8 9l2-2"/>',
    'wash': '<path d="M16 3C11 10 5 15 5 21a11 11 0 0 0 22 0c0-6-6-11-11-18ZM10 21a6 6 0 0 0 6 6"/>',
    'fill': '<path d="M7 4h18v24H7zM11 8v16m5-16v16m5-16v16"/>',
    'seal': '<path d="m6 22 12-12 5 5-12 12Zm10-10 4-4 5 5-4 4M20 8l5-5 4 4-5 5M3 29h26"/>',
    'press': '<path d="M4 5h24M16 5v9M4 28h24M7 21h18v4H7zM9 14h14v4H9zM12 10l4 4 4-4"/>',
    'shield': '<path d="m16 3 11 4v8c0 8-11 14-11 14S5 23 5 15V7Z"/><path d="m10 16 4 4 8-9"/>',
    'fire': '<path d="M17 3c2 8 11 11 9 19a10 10 0 0 1-20-2c0-5 3-8 5-11 0 5 2 6 3 6 1-5 3-7 3-12Z"/><path d="M16 19c4 4 5 8 0 10-5-2-4-6 0-10Z"/>',
    'design': '<path d="M17 4a12 12 0 1 0 0 24h2c3 0 4-4 2-6-2-2-1-4 2-4h2c7 0 5-14-8-14Z"/><circle cx="10" cy="12" r="1"/><circle cx="17" cy="9" r="1"/><circle cx="23" cy="12" r="1"/><circle cx="8" cy="19" r="1"/>',
    'size': '<path d="M3 7h26v18H3zM8 7v5m5-5v3m6-3v5m5-5v3M8 25v-5m5 5v-3m6 3v-5m5 5v-3"/>',
    'bend': '<path d="M4 25C8 8 24 8 28 25M4 25h24M5 8l4 4m18-4-4 4M16 3v6"/>',
    'facade': '<rect x="4" y="3" width="24" height="26" rx="2"/><path d="M4 12h24M4 21h24M12 3v26M21 3v26M7 8l2-2"/>',
    'sound': '<path d="M4 12h6l7-7v22l-7-7H4ZM22 10c4 4 4 8 0 12m4-17c8 7 8 15 0 22"/>',
    'furniture': '<path d="M5 4v15h22V4M5 13h22M3 19h26v5H3zM7 24v5m18-5v5M16 4v9"/>',
    'car': '<path d="m5 13 3-8h16l3 8M3 23V13h26v10ZM7 23v4m18-4v4M7 17h3m12 0h3"/>',
    'home': '<path d="m3 14 13-11 13 11M6 12v17h20V12M12 29V18h8v11"/>',
    'drill': '<path d="M4 5h20v7H13v9H6V12H4zM24 7h6M9 21v8m-4 0h8M17 12v6h6v-6"/>',
}


def e(value):
    return escape(str(value), quote=True)


def fragment(text):
    return BeautifulSoup(text, 'html.parser')


def icon(key):
    return '<svg class="icon" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + PATHS[key] + '</svg>'


def local(node, prefix='../'):
    node = deepcopy(node)
    for el in node.select('[href],[src]'):
        for attr in ['href', 'src']:
            value = el.get(attr)
            if value and not value.startswith(('#', '/', 'http:', 'https:', 'tel:', 'mailto:', 'data:')):
                el[attr] = prefix + value
    return node


def heading(title, eyebrow='', heading_id=''):
    return '<div class="section-head"><div>' + ('<span class="eyebrow">' + e(eyebrow) + '</span>' if eyebrow else '') + '<h2' + (' id="' + e(heading_id) + '"' if heading_id else '') + '>' + e(title) + '</h2></div></div>'


def image(photo, alt):
    return '<img src="../' + e(photo['path']) + '" width="' + str(photo['width']) + '" height="' + str(photo['height']) + '" alt="' + e(alt) + '" loading="lazy" decoding="async"/>'


def more(html, label='Читать подробнее', hero=False):
    return '<details class="partition-more' + (' product-hero-more' if hero else '') + '"><summary><span class="more-closed">' + label + '</span><span class="more-open">Свернуть текст</span><svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></summary><div class="partition-more-copy">' + html + '</div></details>'


def hero(title, title_html, intro, extra, photo, product, catalog_id):
    node = local(HOME.select_one('.hero'))
    node.select_one('.hero-intro').decompose()
    node.insert(0, fragment('<nav class="container partition-breadcrumbs" aria-label="Хлебные крошки"><a href="../index.html">Главная</a><span aria-current="page">' + e(title) + '</span></nav>'))
    node.h1.clear()
    node.h1.append(fragment(title_html))
    node.select_one('.hero-visual img').attrs.update({'src': '../' + photo['path'], 'width': photo['width'], 'height': photo['height'], 'alt': title})
    node.select_one('.hero-copy>p').clear()
    node.select_one('.hero-copy>p').append(fragment(intro))
    if extra:
        node.select_one('.hero-copy>p').insert_after(fragment(more(extra, 'Подробнее о материале', True)))
    node.select_one('.hero-actions .video-link').decompose()
    node.select_one('.hero-actions .button')['data-inquiry'] = 'Расчёт стоимости: ' + title
    node.select_one('.hero-options').clear()
    options = [('unit', 'Однокамерные', 'по вашей формуле и размерам'), ('layers', 'Двухкамерные', 'для окон и фасадов')] if product == 'units' else [('layers', 'Многослойное стекло', 'по вашим размерам'), ('shield', 'Для ваших проектов', 'производство и обработка')]
    for key, label, small in options:
        node.select_one('.hero-options').append(fragment('<button type="button" data-inquiry="' + e(title + ': ' + label) + '">' + icon(key) + '<span>' + label + '<small>' + small + '</small></span></button>'))
    node.select_one('.aside-icon').clear()
    node.select_one('.aside-icon').append(fragment(icon('unit' if product == 'units' else 'layers')))
    node.select_one('.hero-aside p').string = 'Изготовим по вашим размерам и формуле. Подберём количество камер, тип стекла и дополнительную обработку.' if product == 'units' else 'Подберём состав, толщину и обработку многослойного стекла с учётом вашего проекта.'
    node.select_one('.hero-aside .button')['data-inquiry'] = 'Расчёт стоимости: ' + title
    node.select_one('.hero-aside>a')['href'] = '#' + catalog_id
    node.select_one('.hero-aside>a').string = 'Посмотреть виды и цены'
    return str(node)


def catalog(data, title, section_id, intro=''):
    cards = []
    for row in data:
        price = 'от <b>' + e(format(row['price'], ',').replace(',', ' ')) + ' ₽ / м²</b>' if row['price'] else '<b>Цену уточняйте у менеджера!</b>'
        deadline = '<p class="product-deadline">' + e(row['deadline']) + '</p>' if row.get('deadline') else ''
        cards.append('<article class="partition-type"><a class="partition-type-photo" href="' + e(row['href']) + '">' + image(row['photo'], row['title']) + '</a><div class="partition-type-copy"><div class="visual-h3"><a href="' + e(row['href']) + '">' + e(row['title']) + '</a></div><div class="partition-type-specs"><p>' + price + '</p>' + deadline + '</div><button class="button" type="button" data-inquiry="' + e('Заказать: ' + row['title']) + '">Заказать' + ARROW + '</button></div></article>')
    return '<section class="section pale-section" id="' + section_id + '"><div class="container">' + heading(title, 'ВЫБЕРИТЕ СВОЁ РЕШЕНИЕ') + ('<div class="partition-copy product-catalog-intro">' + intro + '</div>' if intro else '') + '<div class="partition-type-grid">' + ''.join(cards) + '</div></div></section>'


def gallery(rows, group, gallery_id='', layout=''):
    return '<div class="product-gallery ' + layout + '"' + (' id="' + gallery_id + '"' if gallery_id else '') + '>' + ''.join('<a class="product-gallery-photo" href="../' + e(row['photo']['path']) + '" data-gallery="' + group + '" data-caption="' + e(row['alt']) + '" aria-label="' + e('Увеличить: ' + row['alt']) + '">' + image(row['photo'], row['alt']) + '</a>' for row in rows) + '</div>'


def contacts(topic):
    phone_icon = '<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 3H4a1 1 0 0 0-1 1c0 10 7 17 17 17a1 1 0 0 0 1-1v-3l-5-2-2 2c-4-1-6-3-7-7l2-2Z"/></svg>'
    return '<div class="product-contact-actions"><div class="product-contact-copy"><span class="product-contact-icon">' + phone_icon + '</span><div class="product-contact-info"><span class="product-contact-label">Обсудим ваш проект</span><a class="product-contact-phone" href="tel:+74957773354">+7 (495) 777 33 54</a></div></div><div class="product-contact-buttons"><button type="button" class="button product-contact-callback" data-inquiry="' + e(topic) + '">Заказать звонок' + ARROW + '</button><button type="button" class="button product-contact-mail" data-mail>Написать письмо' + ARROW + '</button></div></div>'


def table(html, title_id, three=False):
    node = fragment(html).table
    node['class'] = ['product-price-table'] + (['product-price-three'] if three else [])
    node['aria-labelledby'] = title_id
    for th in node.select('thead th'):
        th['scope'] = 'col'
    return '<div class="product-price-table-wrap">' + str(node) + '</div>'


def projects(rows, title='Примеры работ', filter_work=None):
    node = local(HOME.select_one('#projects'))
    node.h2.string = title
    track = node.select_one('.projects-track')
    track.clear()
    for value in rows:
        slug = value['slug'] if isinstance(value, dict) else value
        data = PROJECTS[slug]
        card = local(HOME.select_one('#projects .project-card'))
        card['href'] = '../nashi-obekty/' + slug + '/index.html'
        photo = data['photos'][0]
        card.img.attrs.update({'src': '../' + photo['path'], 'width': photo['width'], 'height': photo['height'], 'alt': data['title']})
        card.select_one('.visual-h3').string = value.get('title', data['title']) if isinstance(value, dict) else data['title']
        card.select_one('.project-number').string = 'ВЫПОЛНЕННЫЕ РАБОТЫ'
        card.select_one('p').string = data['summary']
        track.append(card)
    node.select_one('.all-projects')['href'] = '../nashi-obekty/index.html' + ('?work=' + filter_work + '#portfolio-catalog' if filter_work else '')
    return str(node)


def shared(product, question_text, process_title='Для изделий без монтажа'):
    process = local(HOME.select_one('#process'))
    process.select_one('.process-tabs').decompose()
    process.select_one('#process-0').decompose()
    panel = process.select_one('#process-1')
    panel.attrs.pop('hidden', None)
    panel.attrs.pop('role', None)
    panel.attrs.pop('aria-labelledby', None)
    process.select_one('.process-title').string = process_title
    process.select_one('.section-aside p').clear()
    process.select_one('.section-aside p').append(fragment('От заявки до готового изделия.<br/>Производство и доставка.'))
    question = deepcopy(PARTITIONS.select_one('#questions'))
    question.select_one('.partition-questions-copy p').string = question_text
    question.select_one('textarea')['placeholder'] = 'Ваш вопрос о ' + ('стеклопакетах, формуле, размерах или доставке' if product == 'units' else 'триплексе, толщине, размерах или обработке')
    question.form['data-subject'] = 'Вопрос о ' + ('стеклопакетах' if product == 'units' else 'стекле триплекс')
    return ''.join(str(local(HOME.select_one(sel))) for sel in ['#certificates', '#reviews']) + str(process) + str(local(HOME.select_one('#benefits'))), str(local(HOME.select_one('.clients-section'))) + str(question)


def write_page(slug, product, title, description, main, extra_styles=(), extra_scripts=()):
    prefix = '../' * len(Path(slug).parts)
    head = deepcopy(HOME.head)
    head.title.string = title
    head.select_one('meta[name=description]')['content'] = description
    for script in head.select('script'):
        script.decompose()
    for tag in head.select('link[href]'):
        tag['href'] = prefix + tag['href']
    for name in ['partitions.css', 'product-pages.css', *extra_styles]:
        version = hashlib.sha256((ROOT / 'assets' / name).read_bytes()).hexdigest()[:12]
        head.append(fragment('<link rel="stylesheet" href="' + prefix + 'assets/' + name + '?v=' + version + '"/>'))
    body = []
    for child in HOME.body.children:
        if not getattr(child, 'name', None):
            continue
        if child.name == 'main':
            body.append('<main id="main" data-page="' + slug + '">' + main + '</main>')
        elif child.name != 'script':
            body.append(str(local(child, prefix)))
    for name in ['home.js', 'home-enhancements.js', 'product-pages.js', *extra_scripts]:
        version = hashlib.sha256((ROOT / 'assets' / name).read_bytes()).hexdigest()[:12]
        body.append('<script defer src="' + prefix + 'assets/' + name + '?v=' + version + '"></script>')
    (ROOT / slug).mkdir(parents=True, exist_ok=True)
    (ROOT / slug / 'index.html').write_text('<!DOCTYPE html>\n<html lang="ru">' + str(head) + '<body class="bright-design partitions-page product-page ' + product + '-page">\n' + '\n'.join(body) + '\n</body></html>\n')
    from site_layout import sync_page_layout
    sync_page_layout(ROOT / slug / 'index.html')
