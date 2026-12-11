#!/usr/bin/env python3
"""Build the glazing page from retained source text and current shared components.

Requires beautifulsoup4. Content and source image references: glazing-content.json.
"""
from copy import deepcopy
from html import escape
from pathlib import Path
import hashlib
import json

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / 'assets/glazing-content.json').read_text())
HOME = BeautifulSoup((ROOT / 'index.html').read_text(), 'html.parser')
PARTITIONS = BeautifulSoup((ROOT / 'steklyannye-peregorodki/index.html').read_text(), 'html.parser')
PROJECTS = {p['slug']: p for p in json.loads((ROOT / 'assets/portfolio-projects.json').read_text())['projects']}
ARROW = str(HOME.select_one('.hero-actions .button .icon'))


def e(value):
    return escape(str(value), quote=True)


def fragment(text):
    return BeautifulSoup(text, 'html.parser')


def local(node):
    node = deepcopy(node)
    for el in node.select('[href],[src]'):
        for attr in ['href', 'src']:
            value = el.get(attr)
            if value and not value.startswith(('#', '/', 'http:', 'https:', 'tel:', 'mailto:', 'data:')):
                el[attr] = '../' + value
    return node


PATHS = {
    'facade': '<rect x="4" y="3" width="24" height="26" rx="2"/><path d="M4 12h24M4 21h24M12 3v26M21 3v26M7 8l2-2"/>',
    'warm': '<path d="M7 4h18v24H7zM16 4v24M11 8v16m10-16v16"/><path d="M2 12v8m28-8v8"/>',
    'cold': '<path d="M16 3v26M5 9l22 14M5 23 27 9M12 5l4 4 4-4M12 27l4-4 4 4M5 13l5-1-1-5m18 12-5 1 1 5M5 19l5 1-1 5m18-12-5-1 1-5"/>',
    'home': '<path d="m3 14 13-11 13 11M6 12v17h20V12M12 29V18h8v11"/>',
    'office': '<path d="M4 29h24M7 29V7l11-4v26m0-14 8-4v18M11 11h3m-3 6h3m-3 6h3m8-5h1m-1 5h1"/>',
    'shop': '<path d="M4 13v15h24V13M3 5h26l2 8H1ZM11 28V18h10v10M8 5l-1 8m9-8v8m8-8 1 8"/>',
    'admin': '<path d="m3 11 13-8 13 8ZM5 28h22M8 14v10m8-10v10m8-10v10M4 25h24"/>',
    'other': '<rect x="4" y="4" width="24" height="24" rx="3"/><path d="M16 10v12m-6-6h12"/>',
    'hotel': '<path d="M4 29V4h24v25M11 4v25M4 19h24M16 10h3m4 0h1m-8 5h3m4 0h1M16 29v-6h7v6"/>',
    'cafe': '<path d="M5 12h17v9a7 7 0 0 1-7 7h-3a7 7 0 0 1-7-7Zm17 1h3a4 4 0 0 1 0 8h-3M3 29h23M10 3v5m7-5v5"/>',
    'roof': '<path d="M2 19 16 4l14 15M6 15v14h20V15M9 15h14M16 5v24M5 20h22M12 9l10 11"/>',
    'restaurant': '<path d="M7 3v8m-4-8v5a4 4 0 0 0 8 0V3M7 12v17M25 29V3c-6 2-7 10-7 16h7"/>',
    'atrium': '<path d="M3 29V12l13-9 13 9v17M3 12h26M16 3v26M3 20h26M9 8v21m14-21v21"/>',
    'entrance': '<path d="M3 29h26M5 29V5h22v24M11 5v24m10-13v5M14 9l4-2"/>',
    'ribbon': '<rect x="3" y="4" width="26" height="24" rx="2"/><path d="M3 11h26M3 21h26M10 11v10m6-10v10m6-10v10"/>',
    'pool': '<path d="M3 25c4-5 8 5 13 0s9 5 13 0M3 30c4-5 8 5 13 0s9 5 13 0M9 20V7a4 4 0 0 1 8 0m3 13V7a4 4 0 0 1 8 0M9 12h11M9 18h11"/>',
    'car': '<path d="m5 13 3-8h16l3 8M3 23V13h26v10ZM7 23v4m18-4v4M7 17h3m12 0h3"/>',
    'fire': '<path d="M17 3c2 8 11 11 9 19a10 10 0 0 1-20-2c0-5 3-8 5-11 0 5 2 6 3 6 1-5 3-7 3-12Z"/><path d="M16 19c4 4 5 8 0 10-5-2-4-6 0-10Z"/>',
    'interior': '<path d="M3 28V4h26v24ZM3 28l9-8V4m0 16h17M21 4v24M7 10v6"/>',
    'lift': '<rect x="4" y="3" width="24" height="26" rx="2"/><path d="M4 12h24M16 12v17m-6-5v-6m-2 2 2-2 2 2m10-2v6m-2-2 2 2 2-2M12 8l4-3 4 3"/>',
    'veranda': '<path d="M3 29V12h26v17M2 12l5-8h20l3 8M11 12v17m10-17v17M3 21h26M7 4l4 8m5-8v8m11-8-6 8"/>',
    'tools': '<path d="m23 3-5 5 6 6 5-5a8 8 0 0 1-10 10L8 30l-6-6 11-11A8 8 0 0 1 23 3ZM6 24l2 2"/>',
}


def icon(key):
    return '<svg class="icon" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + PATHS[key] + '</svg>'


def heading(title, eyebrow=''):
    return '<div class="section-head"><div>' + ('<span class="eyebrow">' + e(eyebrow) + '</span>' if eyebrow else '') + '<h2>' + e(title) + '</h2></div></div>'


def image(photo, alt):
    return '<img src="../' + e(photo['path']) + '" width="' + str(photo['width']) + '" height="' + str(photo['height']) + '" alt="' + e(alt) + '" loading="lazy" decoding="async"/>'


hero = local(HOME.select_one('.hero'))
hero.select_one('.hero-intro').decompose()
hero.insert(0, fragment('<nav class="container partition-breadcrumbs" aria-label="Хлебные крошки"><a href="../index.html">Главная</a><span aria-current="page">Остекление зданий</span></nav>'))
photo = PROJECTS['nak-im-chkalova']['photos'][0]
hero.select_one('.hero-visual img').attrs.update({'src': '../' + photo['path'], 'width': photo['width'], 'height': photo['height'], 'alt': 'Стеклянный фасад НАК им. Чкалова — объект компании «Приоргласс»'})
hero.h1.clear()
hero.h1.append(fragment('Остекление<br/><span>зданий</span>'))
hero.select_one('.hero-actions .video-link').decompose()
intro_first, _, intro_rest = DATA['intro'].partition('. ')
hero.select_one('.hero-copy>p').string = intro_first + '.'
hero.select_one('.hero-copy>p').insert_after(fragment('<details class="partition-more glazing-hero-more"><summary><span class="more-closed">Подробнее об остеклении</span><span class="more-open">Свернуть текст</span><svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></summary><div class="partition-more-copy"><p>' + e(intro_rest) + '</p></div></details>'))
hero.select_one('.hero-actions [data-inquiry]')['data-inquiry'] = 'Расчёт стоимости остекления здания'
hero.select_one('.hero-options').clear()
for key, title, small in [('warm', 'Тёплое остекление', 'сохранение тепла внутри'), ('cold', 'Холодное остекление', 'защита от осадков и ветра')]:
    hero.select_one('.hero-options').append(fragment('<button type="button" data-inquiry="' + title + '">' + icon(key) + '<span>' + title + '<small>' + small + '</small></span></button>'))
hero.select_one('.aside-icon').clear()
hero.select_one('.aside-icon').append(fragment(icon('facade')))
hero.select_one('.hero-aside p').string = 'Подберём фасадную систему, изготовим стекло и выполним монтаж. Учитываем архитектуру здания и задачи вашего проекта.'
hero.select_one('.hero-aside .button')['data-inquiry'] = 'Расчёт стоимости остекления здания'
hero.select_one('.hero-aside>a')['href'] = '#glazing-types'
hero.select_one('.hero-aside>a').string = 'Посмотреть виды и цены'

cards = []
for row in DATA['types']:
    price = 'от <b>' + e(format(int(row['price']), ',').replace(',', ' ')) + ' ₽ / м²</b>' if row['price'] else '<b>Цена по запросу</b>'
    cards.append('<article class="partition-type"><a class="partition-type-photo" href="' + e(row['href']) + '">' + image(row['photo'], row['title']) + '</a><div class="partition-type-copy"><div class="visual-h3"><a href="' + e(row['href']) + '">' + e(row['title']) + '</a></div><div class="partition-type-specs"><p>' + price + '</p></div><button class="button" type="button" data-inquiry="' + e('Заказать: ' + row['title']) + '">Заказать' + ARROW + '</button></div></article>')
catalog = '<section class="section pale-section" id="glazing-types"><div class="container">' + heading(DATA['catalogTitle'], 'РЕШЕНИЯ ДЛЯ ВАШЕГО ФАСАДА') + '<div class="partition-type-grid">' + ''.join(cards) + '</div><div class="glazing-consult"><div><span class="eyebrow">ПОМОЖЕМ С ВЫБОРОМ</span><div class="visual-h3">Остались вопросы?</div></div><button class="button" data-inquiry="Консультация по остеклению">Получить консультацию' + ARROW + '</button></div></div></section>'
prices = '<section class="section container" id="glazing-prices"><div class="partition-editorial"><div><span class="eyebrow">ПРОЗРАЧНАЯ СМЕТА</span><h2>' + e(DATA['prices']['title']) + '</h2></div><div class="partition-copy partition-text-panel">' + DATA['prices']['html'] + '</div></div></section>'
profiles = '<section class="section container" id="glazing-profiles">' + heading(DATA['profileTitle'], 'ПРОВЕРЕННЫЕ СИСТЕМЫ') + '<div class="glazing-profile-grid">' + ''.join('<a class="glazing-profile" href="../' + e(row['photo']['path']) + '" data-gallery="profiles" data-caption="' + e('Остекление профилем ' + row['title']) + '" aria-label="' + e('Увеличить: остекление профилем ' + row['title']) + '">' + image(row['photo'], 'Остекление профилем ' + row['title']) + '<span>' + e(row['title']) + '</span></a>' for row in DATA['profiles']) + '</div></section>'
related = '<section class="section pale-section" id="glazing-related"><div class="container">' + heading(DATA['relatedTitle'], 'БОЛЬШЕ ВОЗМОЖНОСТЕЙ') + '<div class="glazing-related-grid">' + ''.join('<a href="' + e(row['href']) + '"><span>' + e(row['title']) + '</span>' + ARROW + '</a>' for row in DATA['related']) + '</div></div></section>'

thermal_html = fragment(DATA['thermal']['html'])
thermal_first = thermal_html.find('p').extract()
thermal = '<section class="section container" id="glazing-systems"><div class="partition-editorial"><div><span class="eyebrow">КОМФОРТ В КАЖДЫЙ СЕЗОН</span><h2>' + e(DATA['thermal']['title']) + '</h2><div class="glazing-system-icons"><span class="partition-icon">' + icon('warm') + '</span><span class="partition-icon">' + icon('cold') + '</span></div></div><div class="partition-copy">' + str(thermal_first) + '<details class="partition-more"><summary><span class="more-closed">Читать подробнее</span><span class="more-open">Свернуть текст</span><svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></summary><div class="partition-more-copy">' + str(thermal_html) + '</div></details></div></div></section>'
keys = ['hotel', 'cafe', 'roof', 'restaurant', 'atrium', 'entrance', 'ribbon', 'home', 'pool', 'car', 'fire', 'office', 'facade', 'interior', 'shop', 'lift', 'veranda']
applications = '<section class="section pale-section" id="glazing-applications"><div class="container">' + heading(DATA['applicationTitle'], 'ДЛЯ ЖИЗНИ И БИЗНЕСА') + '<div class="partition-applications">' + ''.join('<a class="partition-application" href="' + e(row['href']) + '"><span class="partition-icon">' + icon(key) + '</span><div class="visual-h3">' + e(row['title']) + '</div></a>' for key, row in zip(keys, DATA['applications'])) + '</div></div></section>'
technology_html = fragment(DATA['technology']['html'])
tech_intro = technology_html.find('p').extract()
tech_label = technology_html.find('p').extract()
steps = technology_html.select('li')
technology = '<section class="section container" id="glazing-technology">' + heading(DATA['technology']['title'], 'ОТ ПРОЕКТА ДО ГОТОВОГО ФАСАДА') + '<div class="partition-copy glazing-technology-intro">' + str(tech_intro) + str(tech_label) + '</div><ol class="glazing-technology-steps">' + ''.join('<li><span class="partition-icon">' + icon(key) + '</span><p>' + e(step.get_text(' ', strip=True)) + '</p></li>' for key, step in zip(['facade', 'admin', 'other', 'tools', 'home'], steps)) + '</ol></section>'

projects = local(HOME.select_one('#projects'))
projects.h2.string = 'Портфолио'
projects.select_one('.eyebrow').string = 'ПРИМЕРЫ РАБОТ'
track = projects.select_one('.projects-track')
track.clear()
template = HOME.select_one('#projects .project-card')
for slug in DATA['projects']:
    row = PROJECTS[slug]
    card = local(template)
    card['href'] = '../nashi-obekty/' + slug + '/index.html'
    photo = row['photos'][0]
    card.img.attrs.update({'src': '../' + photo['path'], 'width': photo['width'], 'height': photo['height'], 'alt': row['title']})
    card.select_one('.visual-h3').string = row['title']
    card.select_one('.project-number').string = 'ОСТЕКЛЕНИЕ И СТЕКЛОПАКЕТЫ'
    card.select_one('p').string = row['summary']
    track.append(card)
projects.select_one('.all-projects')['href'] = '../nashi-obekty/index.html?work=glazing#portfolio-catalog'

certificates = local(HOME.select_one('#certificates'))
reviews = local(HOME.select_one('#reviews'))
process = deepcopy(PARTITIONS.select_one('#process'))
process.select_one('.section-aside p').clear()
process.select_one('.section-aside p').append(fragment('От первого звонка до готового фасада.<br/>Производство, доставка и монтаж.'))
why = local(HOME.select_one('#benefits'))
clients = local(HOME.select_one('.clients-section'))

profile_options = [('SIAL', 'Сиал-профиль'), ('Realit', 'Реалит'), ('Alutech', 'Алютех'), ('Schuco', 'Schuco'), ('Reynaers', 'Reynaers'), ('Agrisovgaz', 'Агрисовгаз'), ('Tatprof', 'Татпроф'), ('Proverdal', 'Proverdal')]
building_options = [('house', 'Частный дом', 'home'), ('office', 'Офисное здание', 'office'), ('shopping', 'Торговый центр', 'shop'), ('administrative', 'Административное здание', 'admin'), ('other', 'Другое', 'other')]
calculator = '<section class="section pale-section" id="glazing-calculation"><div class="container">' + heading('Расчет стоимости остекления здания', 'ОБСУДИМ ВАШ ПРОЕКТ') + '<form id="glazing-calculator" class="glazing-calculator"><div class="glazing-calculator-top"><fieldset><legend>Тип профиля</legend><div class="glazing-choice-row">' + ''.join('<label class="glazing-choice"><input type="radio" name="profil_type" value="' + val + '" required/>' + icon(key) + '<span>' + title + '</span></label>' for val, title, key in [('hot', 'Теплый', 'warm'), ('cold', 'Холодный', 'cold')]) + '</div></fieldset><label class="glazing-select-label" for="manufacturer">Производитель<select id="manufacturer" name="manufacturer" required><option value="">Выберите профиль</option>' + ''.join('<option value="' + val + '">' + title + '</option>' for val, title in profile_options) + '</select></label></div><fieldset><legend>Тип здания</legend><div class="glazing-building-choices">' + ''.join('<label class="glazing-choice"><input type="radio" name="type_building" value="' + val + '" required/>' + icon(key) + '<span>' + title + '</span></label>' for val, title, key in building_options) + '</div></fieldset><div class="glazing-calculator-top"><label for="glass_area">Площадь остекления, м²<input id="glass_area" name="glass_area" type="number" min="0.1" max="1000000" step="any" inputmode="decimal" placeholder="Например, 150" required/></label><fieldset><legend>Монтажные работы</legend><div class="glazing-choice-row">' + ''.join('<label class="glazing-choice"><input type="radio" name="installation" value="' + val + '" required/><span>' + title + '</span></label>' for val, title in [('Y', 'Нужны'), ('N', 'Не нужны')]) + '</div></fieldset></div><div class="glazing-calculator-contact"><label>Ваше имя<input name="user_name" autocomplete="name" maxlength="100" placeholder="Как к вам обращаться" required/></label><label>Номер телефона<input name="user_tel" type="tel" autocomplete="tel" maxlength="25" pattern="[+0-9() .\\-]{7,25}" placeholder="+7 (___) ___-__-__" required/></label><button class="button" type="submit">Отправить заявку' + ARROW + '</button></div><label class="glazing-consent"><input type="checkbox" name="consent" required checked/><span>Нажимая кнопку, вы соглашаетесь с <a href="https://priorglass.ru/politika/" target="_blank" rel="noopener">политикой конфиденциальности</a> и даёте <a href="https://priorglass.ru/soglashenie/" target="_blank" rel="noopener">согласие на обработку персональных данных</a>.</span></label><p class="questions-status" role="status" hidden></p></form></div></section>'
questions = deepcopy(PARTITIONS.select_one('#questions'))
questions.select_one('.partition-questions-copy p').string = 'Задайте их нашему специалисту! Поможем выбрать фасадную систему, обсудим размеры и монтаж, подготовим расчёт.'
questions.select_one('textarea')['placeholder'] = 'Ваш вопрос об остеклении, профиле, размерах или монтаже'

main = '<main id="main" data-page="osteklenie-zdanij">' + str(hero) + catalog + prices + profiles + related + thermal + applications + technology + str(projects) + str(certificates) + str(reviews) + str(process) + str(why) + calculator + str(clients) + str(questions) + '</main>'
head = deepcopy(HOME.head)
head.title.string = 'Остекление зданий, цены на остекление фасада в Москве — Приоргласс'
head.select_one('meta[name=description]')['content'] = 'Остекление зданий и фасадов в Москве: 10 видов систем, цены за м², проектирование, производство стекла и монтаж. Профильные системы, примеры работ и расчёт стоимости.'
for script in head.select('script'):
    script.decompose()
for tag in head.select('link[href]'):
    tag['href'] = '../' + tag['href']
for name in ['partitions.css', 'glazing.css']:
    version = hashlib.sha256((ROOT / 'assets' / name).read_bytes()).hexdigest()[:12]
    head.append(fragment('<link rel="stylesheet" href="../assets/' + name + '?v=' + version + '"/>'))
body = []
for child in HOME.body.children:
    if not getattr(child, 'name', None):
        continue
    if child.name == 'main':
        body.append(main)
    elif child.name != 'script':
        body.append(str(local(child)))
for name in ['home.js', 'home-enhancements.js', 'glazing.js']:
    version = hashlib.sha256((ROOT / 'assets' / name).read_bytes()).hexdigest()[:12]
    body.append('<script defer src="../assets/' + name + '?v=' + version + '"></script>')
(ROOT / 'osteklenie-zdanij/index.html').write_text('<!DOCTYPE html>\n<html lang="ru">' + str(head) + '<body class="bright-design partitions-page glazing-page">\n' + '\n'.join(body) + '\n</body></html>\n')
print('Built glazing page: 10 types, 8 profile systems, 17 applications, 10 projects, shared documents, process, benefits, clients and source calculator options.')
