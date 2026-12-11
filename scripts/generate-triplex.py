#!/usr/bin/env python3
"""Generate the triplex page from preserved source content and shared components."""
from copy import deepcopy
import json
from product_components import ARROW, HOME, ROOT, catalog, contacts, e, fragment, heading, hero, icon, image, more, projects, shared, table, write_page

data = json.loads((ROOT / 'assets/triplex-content.json').read_text())
start = hero(data['title'], 'Триплекс<br/><span>стекло</span>', fragment(data['introHtml'][0]).get_text(' ', strip=True), ''.join(data['introHtml'][1:]), data['heroPhoto'], 'triplex', 'triplex-catalog')
cards = catalog(data['types'], data['catalogTitle'], 'triplex-catalog', '<p>' + e(data['catalogIntro']) + '</p>')
cost = '<section class="section container" id="triplex-prices">' + heading(data['cost']['title'], 'ЦЕНЫ ОТ ПРОИЗВОДИТЕЛЯ', 'triplex-prices-title') + '<div class="partition-copy"><p>' + data['cost']['introHtml'] + '</p></div>' + table(data['cost']['tableHtml'], 'triplex-prices-title', True) + '<div class="partition-copy partition-text-panel"><p>' + data['cost']['notesHtml'] + '</p></div>' + contacts('Расчёт стоимости стекла триплекс') + '</section>'
services = '<section class="section pale-section" id="triplex-services"><div class="container">' + heading(data['serviceTitle'], 'ДОПОЛНИТЕ ВАШ ЗАКАЗ') + '<div class="product-service-grid">' + ''.join('<a class="product-service" href="' + e(row['href']) + '">' + image(row['photo'], row['title']) + '<div class="product-service-copy"><div class="visual-h3">' + e(row['title']) + '</div>' + ARROW + '</div></a>' for row in data['services']) + '</div></div></section>'
form = deepcopy(HOME.select_one('#inquiry-form'))
form['id'] = 'product-contact-form'
form['data-subject'] = 'Заявка на стекло триплекс'
form.select_one('.form-status')['class'] = ['questions-status']
note = form.select_one('.form-note')
note.replace_with(fragment('<label class="product-consent"><input type="checkbox" name="consent" checked required/><span>Нажимая кнопку, вы соглашаетесь с <a href="https://priorglass.ru/politika/" target="_blank" rel="noopener">политикой конфиденциальности</a> и даёте <a href="https://priorglass.ru/soglashenie/" target="_blank" rel="noopener">согласие на обработку персональных данных</a>.</span></label>'))
lead = '<section class="partition-questions product-lead" id="triplex-contact"><div class="container partition-questions-grid"><div class="partition-questions-copy"><span class="eyebrow">ОБСУДИМ ВАШ ПРОЕКТ</span><h2>Оставить заявку</h2><p>' + e(data['leadText']) + '</p><a href="tel:+74957773354">+7 (495) 777-33-54</a></div><div class="partition-questions-form">' + str(form) + '</div></div></section>'
technology = '<section class="section container" id="triplex-technology">' + heading(data['technologyTitle'], 'ТЕХНОЛОГИИ ПРОИЗВОДСТВА') + '<div class="partition-copy"><p>' + e(data['technologyIntro']) + '</p></div><div class="product-method-grid">' + ''.join('<article class="product-method"><div class="product-method-photo">' + image(row['photo'], row['title']) + '</div><div class="product-method-copy"><div class="visual-h3">' + e(row['title']) + '</div><p>' + e(row['text']) + '</p></div></article>' for row in data['technologies']) + '</div></section>'
features = '<section class="section pale-section" id="triplex-features"><div class="container">' + heading(data['featureTitle'], 'СВОЙСТВА МАТЕРИАЛА') + '<div class="product-feature-grid">' + ''.join('<article class="product-feature"><span class="partition-icon">' + icon(key) + '</span><div class="visual-h3">' + e(row['title']) + '</div><p>' + e(row['text']) + '</p></article>' for key, row in zip(['shield', 'bend', 'shield', 'sound', 'fire', 'design'], data['features'])) + '</div></div></section>'
applications = '<section class="section container" id="triplex-applications">' + heading(data['applicationTitle'], 'ДЛЯ ЖИЗНИ И БИЗНЕСА') + '<div class="partition-copy"><p>' + e(data['applicationIntro']) + '</p></div><div class="product-application-grid">' + ''.join('<article class="product-application">' + image(row['photo'], row['title']) + '<div class="product-application-copy"><div class="visual-h3">' + e(row['title']) + '</div><p>' + e(row['text']) + '</p></div></article>' for row in data['applications']) + '</div></section>'
buy_content = fragment(data['buy']['html'])
photo_paragraph = buy_content.select_one('p:has(img)')
photo_paragraph['class'] = ['product-story-photo']
photo_paragraph.extract()
first = buy_content.find('p').extract()
buy = '<section class="section pale-section" id="triplex-supplier"><div class="container">' + heading(data['buy']['title'], 'СОБСТВЕННОЕ ПРОИЗВОДСТВО') + '<div class="product-story-grid">' + str(photo_paragraph) + '<div class="partition-copy">' + str(first) + more(str(buy_content)) + '</div></div></div></section>'
common, ending = shared('triplex', 'Поможем выбрать состав и толщину триплекса, обсудим размеры и обработку.', data['processTitle'])
main = start + cost + cards + services + lead + technology + features + applications + buy + projects(data['projects'], 'Портфолио') + common + ending
write_page('tripleks-steklo', 'triplex', 'Закаленное стекло триплекс: изготовление, цены за м² — Приоргласс', 'Стекло триплекс от производителя: цены по толщине и виду стекла, технологии изготовления, свойства и применение. Обработка, портфолио и расчёт заказа.', main)
print('Built triplex page: 4 products with deadlines, 4 price rows, 5 services, 2 methods, 6 properties, 5 application areas and 7 original portfolio objects.')
