#!/usr/bin/env python3
"""Import the original two-group glass products catalogue with common site components."""
from copy import deepcopy
import json
from product_components import ARROW, HOME, PARTITIONS, ROOT, contacts, e, fragment, icon, image, local, write_page
from site_layout import standard_hero

data = json.loads((ROOT / 'assets/glass-manufacturing-content.json').read_text())
photo = data['hero']
visual = '<img src="../' + e(photo['path']) + '" width="' + str(photo['width']) + '" height="' + str(photo['height']) + '" alt="Производство стеклоизделий: обработка стеклянных панелей" loading="eager" fetchpriority="high" decoding="async"/>'
actions = '<button class="button" type="button" data-inquiry="Расчёт стоимости: Производство изделий из стекла">Рассчитать стоимость' + ARROW + '</button><a class="portfolio-intro-link" href="#glass-products">Виды стеклоизделий</a>'
start = standard_hero(data['title'], data['introHtml'], visual, eyebrow='Производство', actions_html=actions)
energy = '<svg class="icon" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="7" width="13" height="22" rx="2"/><path d="M9 7v22M6 12l1-1M20 17a6 6 0 1 0 0-12M24 1v2m6 5-2 1m2 8-2-1M19 3l1 2M21 21l1-2"/></svg>'
keys = ['unit', 'design', 'shield', 'bend', 'layers', None]
features = '<div class="manufacturing-feature-grid" aria-label="Виды производимых стеклоизделий">' + ''.join('<a class="manufacturing-feature" href="' + e(row['href']) + '"><span class="partition-icon">' + (icon(key) if key else energy) + '</span><div class="visual-h3">' + e(row['title']) + '</div><span class="manufacturing-feature-arrow">' + ARROW + '</span></a>' for row, key in zip(data['cards'][:6], keys)) + '</div>'
photos = '<div class="manufacturing-photo-grid" aria-label="Материалы и изделия из стекла">' + ''.join('<a class="manufacturing-card" href="' + e(row['href']) + '"><div class="manufacturing-card-photo">' + image(row['photo'], row['title']) + '</div><div class="manufacturing-card-caption"><div class="visual-h3">' + e(row['title']) + '</div><span class="manufacturing-card-arrow">' + ARROW + '</span></div></a>' for row in data['cards'][6:]) + '</div>'
catalog = '<section class="section container" id="glass-products" aria-label="Виды стеклоизделий">' + features + photos + contacts('Производство изделий из стекла на заказ') + '</section>'
why = str(local(HOME.select_one('#benefits')))
questions = deepcopy(PARTITIONS.select_one('#questions'))
questions.select_one('.partition-questions-copy p').string = 'Задайте их нашему специалисту!'
questions.select_one('textarea')['placeholder'] = 'Ваш вопрос о производстве изделий из стекла'
questions.form['data-subject'] = 'Вопрос о производстве изделий из стекла'
write_page('proizvodstvo-izdelij-iz-stekla', 'glass-manufacturing', data['title'], '', start + catalog + why + str(questions), extra_styles=('glass-manufacturing.css',))
print('Built manufacturing catalogue: 6 vector product cards, 12 HD image cards, common hero, original content and source SEO, Why Us, Questions and project contact strip.')
