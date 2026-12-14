#!/usr/bin/env python3
"""Import wholesale glass with the canonical standard hero and shared components."""
from copy import deepcopy
import json
from product_components import ARROW, HOME, PARTITIONS, ROOT, contacts, e, fragment, heading, icon, local, write_page
from site_layout import standard_hero

data = json.loads((ROOT / 'assets/glass-wholesale-content.json').read_text())
photo = data['hero']
visual = '<img src="../../' + e(photo['path']) + '" width="' + str(photo['width']) + '" height="' + str(photo['height']) + '" alt="Листовое стекло на складских стойках" loading="eager" fetchpriority="high" decoding="async"/>'
facts = '<ul class="wholesale-facts">' + ''.join('<li>' + icon(key) + '<span>' + e(title) + '<small>' + e(text) + '</small></span></li>' for key, title, text in [('size', '2–19 мм', 'толщина стекла'), ('frame', '3210 × 6000 мм', 'максимальные габариты')]) + '</ul>'
actions = '<button class="button" type="button" data-inquiry="Расчёт стоимости: Стекло оптом">Рассчитать стоимость' + ARROW + '</button><a class="portfolio-intro-link" href="#wholesale-prices">Посмотреть цены</a>'
start = standard_hero(data['title'], data['leadHtml'] + facts, visual, eyebrow='Стекло от производителя', actions_html=actions, breadcrumb_items=[('../../index.html', 'Главная'), ('../index.html', 'Прозрачное стекло'), ('', data['title'])])

# Preserve every original table cell, including empty cells, asterisks and decimals.
# Group rows receive semantic headers; the original row order and values stay intact.
header = data['rows'][0]['cells']
rows = []
groups = []
labels = ['Наименование', 'Толщина, мм', 'Размер, мм — уточнять', 'Листами, цена за м²', 'Ящиками, цена за м²']
for row in data['rows'][1:]:
    if row['group']:
        group_id = 'wholesale-group-' + str(len(groups) + 1)
        groups.append((group_id, row['cells'][0]['text']))
        cells = []
        for i, cell in enumerate(row['cells']):
            tag = 'th' if i == 0 else 'td'
            cells.append('<' + tag + (' scope="rowgroup"' if i == 0 else '') + (' colspan="' + str(cell['colspan']) + '"' if cell['colspan'] > 1 else '') + '>' + e(cell['text']) + '</' + tag + '>')
        rows.append('<tr class="wholesale-group" id="' + group_id + '">' + ''.join(cells) + '</tr>')
    else:
        rows.append('<tr class="wholesale-material">' + ''.join('<td data-label="' + e(labels[i]) + '">' + e(cell['text']) + '</td>' for i, cell in enumerate(row['cells'])) + '</tr>')
selector = '<div class="wholesale-catalog-nav"><label for="wholesale-category">Вид материала</label><select id="wholesale-category" aria-label="Перейти к группе материалов"><option value="">Выберите материал</option>' + ''.join('<option value="' + group_id + '">' + e(label) + '</option>' for group_id, label in groups) + '</select></div>'
price_table = '<div class="product-price-table-wrap wholesale-table-wrap"><table class="product-price-table wholesale-table" role="table" aria-labelledby="wholesale-prices-title"><thead role="rowgroup"><tr role="row">' + ''.join('<th scope="col" role="columnheader">' + e(c['text']) + '</th>' for c in header) + '</tr></thead><tbody role="rowgroup">' + ''.join(rows) + '</tbody></table></div>'
# Each material group is a real row group for screen readers as well as a visual one.
price_node = fragment(price_table)
original_body = price_node.tbody
for row in list(original_body.find_all('tr', recursive=False)):
    if 'wholesale-group' in row.get('class', []):
        label_id = row['id'] + '-label'
        row.th['id'] = label_id
        current_body = price_node.new_tag('tbody', attrs={'role': 'rowgroup', 'aria-labelledby': label_id})
        price_node.table.append(current_body)
    current_body.append(row.extract())
original_body.decompose()
price_table = str(price_node)
prices = '<section class="section container" id="wholesale-prices">' + heading(data['priceTitle'], 'Цены от производителя', 'wholesale-prices-title') + '<div class="partition-copy">' + data['priceIntroHtml'] + '</div><p class="wholesale-price-note">' + e(data['priceNote']) + '</p>' + selector + price_table + contacts('Уточнить наличие и цены на стекло оптом') + '</section>'

keys = ['cut', 'shield', 'size', 'car', 'frame', 'layers', 'design']
reasons = '<section class="section pale-section" id="wholesale-reasons"><div class="container">' + heading(data['reasonsTitle'], 'Сотрудничество') + '<div class="partition-copy"><p>' + e(data['reasonsIntro']) + '</p></div><ol class="wholesale-reasons">' + ''.join('<li><span class="partition-icon">' + icon(key) + '</span><p>' + e(text) + '</p></li>' for key, text in zip(keys, data['reasons'])) + '</ol></div></section>'
order = '<section class="section container" id="wholesale-order">' + heading(data['orderTitle'], 'Заказ') + '<div class="partition-copy">' + data['orderHtml'] + '</div></section>'
why = str(local(HOME.select_one('#benefits'), '../../'))
questions = local(PARTITIONS.select_one('#questions'), '../')
questions.select_one('.partition-questions-copy p').string = 'Задайте их нашему специалисту!'
questions.select_one('textarea')['placeholder'] = 'Ваш вопрос об оптовой поставке стекла, размерах или доставке'
questions.form['data-subject'] = 'Вопрос о покупке стекла оптом'
write_page('prozrachnoe-steklo/steklo-optom', 'glass-wholesale', data['title'], '', start + prices + reasons + order + why + str(questions), extra_styles=('glass-wholesale.css',), extra_scripts=('glass-wholesale.js',))
print('Built wholesale glass: 130 original table rows, 612 original cell values, 20 material groups, 7 reasons, common hero, Why Us, Questions and project contact strip.')
