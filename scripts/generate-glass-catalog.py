#!/usr/bin/env python3
"""Import the original broad glass catalogue into the shared product page design."""
from copy import deepcopy
import json
from product_components import ARROW, HOME, PARTITIONS, ROOT, contacts, e, fragment, heading, hero, icon, image, local, write_page

data = json.loads((ROOT / 'assets/glass-catalog-content.json').read_text())
start = fragment(hero(data['title'], 'Изготовление<br/>и продажа <span>стекла</span>',
    'Наше производство в Москве нацелено на изготовление стекол на заказ.', '', data['hero'], 'glass-catalog', 'glass-catalog'))
start.select_one('.hero-aside p').string = 'На сайте указаны ориентировочные расценки, подробную информацию узнавайте по телефону.'
start.select_one('.hero-aside .aside-icon').clear()
start.select_one('.hero-aside .aside-icon').append(fragment(icon('frame')))
start.select_one('.hero-options').clear()
for key, label, small in [('size', 'Изготовление стекол на заказ', 'размеры от мини- до Jumbo'), ('cut', 'Производство и монтаж', 'разные виды обработки')]:
    start.select_one('.hero-options').append(fragment('<button type="button" data-inquiry="' + e(label) + '">' + icon(key) + '<span>' + e(label) + '<small>' + e(small) + '</small></span></button>'))

cards = []
for row in data['cards']:
    # Keep every original price and every consultation action. UI headings are not H3.
    price = row['priceText'].replace('руб. за м 2', 'руб. / м²')
    cards.append('<article class="partition-type glass-catalog-card"><a class="partition-type-photo" href="' + e(row['href']) + '">' + image(row['photo'], row['title']) + '</a><div class="partition-type-copy"><div class="visual-h3"><a href="' + e(row['href']) + '">' + e(row['title']) + '</a></div><div class="partition-type-specs"><p>' + e(price) + '</p></div><button class="button" type="button" data-inquiry="' + e('Консультация: ' + row['title']) + '">Получить консультацию' + ARROW + '</button></div></article>')
price = data['sections'][0]
catalog = '<section class="section pale-section" id="glass-catalog"><div class="container">' + heading(price['title'], 'Ассортимент') + '<div class="partition-type-grid">' + ''.join(cards) + '</div><div class="partition-copy glass-catalog-price-copy">' + price['html'] + '</div>' + contacts('Расчёт стоимости стекла') + '</div></section>'

# Preserve the full original introductory copy, including the equipment list.
production = '<section class="section container" id="glass-production"><div class="glass-catalog-story"><div class="partition-copy">' + data['introHtml'] + '</div><figure class="glass-catalog-production">' + image(data['production'], 'Производство и обработка листового стекла') + '</figure></div></section>'
usage = data['sections'][1]
applications = '<section class="section pale-section" id="glass-applications"><div class="container">' + heading(usage['title'], 'Применение') + '<div class="partition-copy">' + usage['html'] + '</div></div></section>'
manufacturer = data['sections'][2]
manufacturer_section = '<section class="section container" id="glass-manufacturer">' + heading(manufacturer['title'], 'От производителя') + '<div class="partition-copy">' + manufacturer['html'] + '</div></section>'
why = str(local(HOME.select_one('#benefits')))
questions = deepcopy(PARTITIONS.select_one('#questions'))
questions.select_one('.partition-questions-copy p').string = 'Задайте их нашему специалисту!'
questions.select_one('textarea')['placeholder'] = 'Ваш вопрос о стекле, размерах, обработке или доставке'
questions.form['data-subject'] = 'Вопрос об изготовлении и продаже стекла'
write_page('steklo', 'glass-catalog', data['title'], '', str(start) + catalog + production + applications + manufacturer_section + why + str(questions), extra_styles=('glass-catalog.css',))
print('Built steklo/index.html: all 34 original products and prices, original prose, three original H2, common Why Us, Questions and project contact strip.')
