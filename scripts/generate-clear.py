#!/usr/bin/env python3
"""Import transparent glass content using the glass-unit/triplex presentation."""
from copy import deepcopy
import json
from product_components import ARROW, HOME, PARTITIONS, ROOT, contacts, e, fragment, heading, hero, icon, image, local, more, write_page

data = json.loads((ROOT / 'assets/clear-content.json').read_text())
visuals = json.loads((ROOT / 'assets/clear-visuals.json').read_text())
intro = fragment(data['introHtml']).get_text(' ', strip=True)
lead, _, _ = intro.partition('Мы с радостью')
extra = fragment(data['introHtml'])
# Keep the original linked introductory paragraph in the expandable copy.
start = fragment(hero(data['title'], 'Прозрачное<br/><span>стекло</span>', lead.strip(), str(extra), visuals['hero'], 'clear', 'clear-prices'))
start.select_one('.hero-options').clear()
for key, label, small in [('size', '2–19 мм', 'толщина прозрачного стекла'), ('frame', '3210 × 6000 мм', 'максимальный формат листа')]:
    start.select_one('.hero-options').append(fragment('<button type="button" data-inquiry="' + e('Прозрачное стекло: ' + label) + '">' + icon(key) + '<span>' + label + '<small>' + small + '</small></span></button>'))
start.select_one('.hero-aside .aside-icon').clear()
start.select_one('.hero-aside .aside-icon').append(fragment(icon('frame')))
start.select_one('.hero-aside p').string = 'Подберём толщину, размеры и обработку прозрачного стекла марки М1. Рассчитаем поставку листами или в нарезку.'
start.select_one('.hero-aside>a').string = 'Посмотреть толщины и цены'

usage = data['usage']
features = '<ul class="product-feature-grid clear-use-grid">' + ''.join('<li class="product-feature"><span class="partition-icon">' + icon(key) + '</span><div class="visual-h3">' + e(title) + '</div><p>' + e(text) + '</p></li>' for key, title, text in zip(['frame', 'home', 'facade'], ['4–6 мм', '8–12 мм', '15 и 19 мм'], usage['items'])) + '</ul>'
use = '<section class="section pale-section" id="clear-applications"><div class="container">' + heading(usage['title'], 'Под вашу задачу') + '<div class="partition-copy">' + usage['introHtml'] + '</div>' + features + '<div class="partition-copy clear-processing">' + usage['processingHtml'][0] + more(''.join(usage['processingHtml'][1:]), 'Обработка и особенности толщины') + '</div>' + contacts('Подбор толщины и обработки прозрачного стекла') + '</div></section>'

wholesale = data['wholesale']
rows = []
for row in wholesale['rows']:
    # One high-resolution material photograph illustrates clear glass at every thickness;
    # thickness and weight are supplied as real text, not simulated image measurements.
    photo = '<a class="clear-sample" href="../' + e(visuals['sample']['path']) + '" data-gallery="clear-samples" data-caption="Прозрачное листовое стекло — образец материала" aria-label="Увеличить образец прозрачного стекла">' + image(visuals['sample'], 'Образец прозрачного листового стекла') + '<span class="clear-thickness" aria-hidden="true">' + str(row['thickness']) + ' мм</span></a>'
    prices = ''.join('<p>' + e(p) + '</p>' for p in row['prices']) if row['prices'] else '<p class="clear-price-request">Цену уточняйте у менеджера</p>'
    rows.append('<tr role="row"><td role="cell" class="clear-name"><a href="' + e(row['href']) + '">' + e(row['title']) + '</a><button type="button" class="button clear-order" data-inquiry="' + e('Заказать: ' + row['title']) + '">Заказать' + ARROW + '</button></td><td role="cell" class="clear-photo-cell">' + photo + '</td><td role="cell" data-label="Вес, кг/м²" class="clear-weight">' + e(row['weight']) + '</td><td role="cell" data-label="Цена" class="clear-prices">' + prices + '</td></tr>')
price_table = '<div class="product-price-table-wrap clear-table-wrap"><table class="product-price-table clear-price-table" role="table" aria-labelledby="clear-prices-title"><thead role="rowgroup"><tr role="row">' + ''.join('<th scope="col" role="columnheader">' + e(label) + '</th>' for label in wholesale['headers']) + '</tr></thead><tbody role="rowgroup">' + ''.join(rows) + '</tbody></table></div>'
cost = '<section class="section container" id="clear-prices">' + heading(wholesale['title'], 'Цены от производителя', 'clear-prices-title') + '<div class="partition-copy">' + ''.join(wholesale['introHtml']) + '</div>' + price_table + contacts('Расчёт стоимости прозрачного стекла') + '</section>'

why = str(local(HOME.select_one('#benefits')))
questions = deepcopy(PARTITIONS.select_one('#questions'))
questions.select_one('.partition-questions-copy p').string = 'Поможем выбрать толщину прозрачного стекла, обсудим размеры, обработку и доставку.'
questions.select_one('textarea')['placeholder'] = 'Ваш вопрос о прозрачном стекле, толщине, размерах или обработке'
questions.form['data-subject'] = 'Вопрос о прозрачном стекле'
write_page('prozrachnoe-steklo', 'clear', 'Прозрачное стекло на заказ в Москве: толщины и цены — Приоргласс', 'Прозрачное листовое стекло М1 толщиной 2–19 мм. Цены на нарезку, листы и ящики, вес по толщине, обработка и заказ у производителя.', str(start) + use + cost + why + str(questions), extra_styles=('clear.css',))
print('Built transparent glass: full source copy, 10 thicknesses, 22 price lines, common hero, Why Us and Questions.')
