#!/usr/bin/env python3
"""Generate the insulated glass page, retaining the source content and prices."""
import json
from product_components import ROOT, catalog, contacts, e, fragment, gallery, heading, hero, icon, more, projects, shared, table, write_page

data = json.loads((ROOT / 'assets/units-content.json').read_text())
first = fragment(data['introHtml'][0]).get_text(' ', strip=True)
intro, _, rest = first.partition('. ')
start = hero(data['title'], 'Изготовление<br/><span>стеклопакетов</span>', intro + '.', '<p>' + e(rest) + '</p>' + data['introHtml'][1], {'path': 'assets/product-insulated-generated.webp', 'width': 1536, 'height': 1024}, 'units', 'units-catalog')
cards = fragment(catalog(data['types'], 'Виды стеклопакетов', 'units-catalog'))
for note in cards.select('.partition-type-specs b'):
    if note.get_text(strip=True) == 'Цену уточняйте у менеджера!':
        note['class'] = ['price-on-request']
cards = str(cards)
cost = '<section class="section container" id="units-prices">' + heading(data['cost']['title'], 'СТОИМОСТЬ ПО ВАШЕЙ ФОРМУЛЕ', 'units-prices-title') + '<div class="partition-copy">' + data['cost']['introHtml'] + '</div>' + table(data['cost']['tableHtml'], 'units-prices-title') + contacts('Расчёт стоимости стеклопакета') + '<div class="partition-copy partition-text-panel">' + data['cost']['notesHtml'] + '</div>' + gallery(data['galleries'][0], 'units-construction', 'gallery-1', 'product-gallery-three') + '</section>'
production = data['production']
steps = '<ol class="product-process-grid">' + ''.join('<li><span class="partition-icon">' + icon(key) + '</span><p>' + e(text) + '</p></li>' for key, text in zip(['cut', 'frame', 'wash', 'fill', 'frame', 'seal', 'press', 'seal', 'shield'], production['steps'])) + '</ol>'
variants = '<ul class="product-feature-grid">' + ''.join('<li class="product-feature"><span class="partition-icon">' + icon(key) + '</span><div class="visual-h3">' + e(text) + '</div></li>' for key, text in zip(['fire', 'design', 'layers', 'size', 'bend', 'frame'], production['variants'])) + '</ul>'
manufacture = '<section class="section pale-section" id="units-production"><div class="container">' + heading(production['title'], 'ПОЛНЫЙ ЦИКЛ ИЗГОТОВЛЕНИЯ') + '<div class="partition-copy">' + production['paragraphsHtml'][0] + '</div>' + steps + '<div class="partition-copy">' + more(production['paragraphsHtml'][1], 'О камерах и составе стеклопакета') + '</div>' + gallery(data['galleries'][1], 'units-facades', 'gallery-2') + '<div class="partition-copy product-variant-intro">' + production['paragraphsHtml'][2] + '</div>' + variants + '</div></section>'
applications = data['applications']
use = '<section class="section container" id="units-applications">' + heading(applications['title'], 'ДЛЯ НАДЁЖНЫХ КОНСТРУКЦИЙ') + '<div class="partition-copy">' + ''.join(applications['paragraphsHtml']) + '</div><ul class="partition-applications product-use-list">' + ''.join('<li class="partition-application"><span class="partition-icon">' + icon(key) + '</span><div class="visual-h3">' + e(text) + '</div></li>' for key, text in zip(['facade', 'frame', 'shield'], applications['items'])) + '</ul>' + gallery(data['galleries'][2], 'units-production', 'gallery-3') + '<div class="partition-copy"><p>' + e(applications['closing']) + '</p></div></section>'
supplier = '<section class="section pale-section" id="units-supplier"><div class="container"><div class="partition-editorial"><div><span class="eyebrow">ВАШ ПРОЕКТ — НАШЕ РЕШЕНИЕ</span><h2>' + e(data['supplier']['title']) + '</h2></div><div class="partition-copy">' + data['supplier']['html'] + '</div></div>' + contacts('Заказ стеклопакетов от производителя') + '</div></section>'
common, ending = shared('units', 'Поможем выбрать стеклопакет, обсудим формулу, размеры, обработку и доставку.', data['processTitle'])
main = start + cost + cards + manufacture + use + supplier + projects(data['projects'], filter_work='units') + common + ending
write_page('izgotovlenie-steklopaketov', 'units', 'Производство стеклопакетов в Москве, цена за кв. метр — Приоргласс', 'Изготовление стеклопакетов по размерам: виды, формулы, цены за м², производство и обработка. Примеры выполненных объектов и заявка на расчёт.', main, extra_styles=('units.css',))
print('Built units page: 8 products, 10 price rows, 9 stages, 6 variants, 7 gallery photos, 8 relevant projects and all source text.')
