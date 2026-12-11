#!/usr/bin/env python3
"""Build the contact page from freshly retained official company information."""
from copy import deepcopy
import json
from product_components import ARROW, HOME, PARTITIONS, ROOT, e, fragment, heading, icon, image, local, write_page

data = json.loads((ROOT / 'assets/contacts-content.json').read_text())
pin = '<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.8"/></svg>'
phone = '<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 3H4a1 1 0 0 0-1 1c0 10 7 17 17 17a1 1 0 0 0 1-1v-3l-5-2-2 2c-4-1-6-3-7-7l2-2Z"/></svg>'
clock = '<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 6v7l4 2"/></svg>'
mail = '<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 6 9 7 9-7"/></svg>'
hero = '<section class="contacts-intro"><nav class="container partition-breadcrumbs" aria-label="Хлебные крошки"><a href="../index.html">Главная</a><span aria-current="page">Контакты</span></nav><div class="container contacts-intro-grid"><div><span class="eyebrow">ПРИОРГЛАСС — НА СВЯЗИ</span><h1>Контакты</h1><p>Обсудим ваш проект, подберём стекло и поможем оформить заказ.</p></div><div class="contacts-intro-actions"><a class="contacts-main-phone" href="tel:+74957773354">' + phone + '+7 (495) 777-33-54</a><div><button class="button" type="button" data-mail>Написать письмо' + mail + '</button><button class="button" type="button" data-inquiry="Заказать звонок">Заказать звонок' + ARROW + '</button></div></div></div></section>'
tabs = '<div class="contacts-tabs" role="tablist" aria-label="Контактная информация">' + ''.join('<button type="button" role="tab" id="contact-tab-' + str(i) + '" aria-controls="' + row['id'] + '" aria-selected="' + ('true' if i == 0 else 'false') + '" tabindex="' + ('0' if i == 0 else '-1') + '">' + e(row['title']) + '</button>' for i, row in enumerate(data['tabs'])) + '</div>'
primary = '<div class="contact-card-grid">' + ''.join('<article class="contact-card"><span class="contact-card-icon">' + glyph + '</span><div>' + text + '</div></article>' for glyph, text in zip([pin, phone, clock, clock, mail], data['primaryHtml'])) + '</div>'
regional_contacts = '<div class="contacts-regional-connect">' + ''.join('<div>' + text + '</div>' for text in data['regionalContactsHtml']) + '</div>'
regions = '<div class="contacts-region-search"><label for="contact-city-search">Найти представительство</label><input id="contact-city-search" type="search" placeholder="Введите город или адрес" autocomplete="off"/></div><div class="contacts-region-grid">' + ''.join('<article class="contact-region"><span class="contact-card-icon">' + pin + '</span><div><div class="visual-h3">' + e(row['city']) + '</div><p>' + e(row['address']) + '</p></div></article>' for row in data['regions']) + '</div><p class="contacts-region-empty" role="status" hidden>Представительство не найдено. Проверьте город или позвоните по телефону 8 (800) 775-53-18.</p>'
pdf = '<div class="contacts-document">' + icon('shield') + '<div><h2>' + e(data['tabs'][2]['title']) + '</h2><a class="button" href="../' + e(data['soutPdf']) + '" download>Скачать' + ARROW + '</a></div></div>'
panels = '<section class="section container" id="contact-details">' + tabs + ''.join('<div class="contacts-panel" role="tabpanel" aria-labelledby="contact-tab-' + str(i) + '" id="' + row['id'] + '"' + (' hidden' if i else '') + '>' + [primary, '<h2>' + e(data['tabs'][1]['title']) + '</h2>' + regional_contacts + regions, pdf][i] + '</div>' for i, row in enumerate(data['tabs'])) + '</section>'
invitation = '<section class="section pale-section"><div class="container contacts-invitation"><div><span class="eyebrow">ВСТРЕТИМСЯ В ОФИСЕ</span><p>' + e(data['invitation']['text']) + '</p><button class="button" type="button" data-inquiry="Договориться о встрече в офисе">Договориться о встрече' + ARROW + '</button></div>' + image(data['invitation']['photo'], 'Автомобиль для поездки в офис «Приоргласс»') + '</div></section>'
maps = '<section class="section container" id="contacts-production">' + heading('Наши производства', 'ОТ ПРОИЗВОДСТВА ДО МОНТАЖА') + '<div class="contacts-map-grid">' + ''.join('<article class="contact-map-card"><div class="contact-map-heading"><span class="contact-card-icon">' + pin + '</span><div class="visual-h3">' + e(row['title']) + '</div></div><div class="contact-map" data-map-src="' + e(row['src']) + '"><button class="button" type="button" data-load-map>Показать карту' + ARROW + '</button></div><a class="contacts-map-link" href="' + e(row['src']) + '" target="_blank" rel="noopener">Открыть карту в новом окне' + ARROW + '</a></article>' for row in data['maps']) + '</div></section>'
table = fragment(data['requisitesTableHtml']).table
table['class'] = ['contacts-requisites-table']
table['aria-labelledby'] = 'contacts-requisites-title'
for row in table.select('tr'):
    row.td.name = 'th'
    row.th['scope'] = 'row'
requisites = '<section class="section pale-section" id="contacts-requisites"><div class="container">' + heading('Реквизиты', 'ИНФОРМАЦИЯ О КОМПАНИИ', 'contacts-requisites-title') + '<div class="contacts-requisites">' + str(table) + '</div></div></section>'
portals = '<section class="section container contacts-portals">' + heading('Мы на порталах поставщиков', 'ОТКРЫТЫ К СОТРУДНИЧЕСТВУ') + '<div class="portal-grid">' + ''.join('<div>' + image(row['photo'], row['title']) + '<p>' + e(row['title']) + '</p></div>' for row in data['suppliers']) + '</div></section>'
questions = deepcopy(PARTITIONS.select_one('#questions'))
questions.select_one('.partition-questions-copy p').string = 'Задайте их нашему специалисту! Обсудим ваш проект, производство, доставку и встречу в офисе.'
questions.select_one('textarea')['placeholder'] = 'Ваш вопрос о заказе, доставке или встрече'
questions.form['data-subject'] = 'Вопрос со страницы контактов'
main = hero + panels + invitation + maps + requisites + portals + str(local(HOME.select_one('#benefits'))) + str(questions)
write_page('kontakty', 'contacts', 'Контакты — офис, производство и представительства | Приоргласс', 'Контакты компании «Приоргласс»: офис в Москве, производство, телефоны, режим работы, региональные представительства и реквизиты.', main, extra_styles=('contacts.css',), extra_scripts=('contacts.js',))
print('Built contacts: 3 accessible tabs, 25 offices, 17 company requisites, source PDF, both original maps, 6 supplier portals and shared forms.')
