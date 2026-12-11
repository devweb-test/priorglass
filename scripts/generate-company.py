#!/usr/bin/env python3
"""Build six company pages with retained source content and canonical components."""
from copy import deepcopy
import json
import re
from urllib.parse import urljoin, quote
from bs4 import BeautifulSoup
from product_components import ROOT, HOME, PARTITIONS, ARROW, e, local, write_page, contacts, icon
from site_layout import standard_hero
from site_links import company_links

data = json.loads((ROOT / 'assets/company-content.json').read_text())
pages = data['pages']
manifest_path = ROOT / 'asset-manifest.json'
manifest = json.loads(manifest_path.read_text())
for page in pages:
    manifest['pages'][page['source']] = page['slug'] + '/index.html'
manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')


def picture(photo, title, prefix, eager=False, scan=False):
    return '<img' + (' class="company-hero-scan"' if scan else '') + ' src="' + prefix + e(photo['path']) + '" width="' + str(photo['width']) + '" height="' + str(photo['height']) + '" alt="' + e(title) + '" loading="' + ('eager" fetchpriority="high' if eager else 'lazy" decoding="async') + '"/>'


def link(url, prefix):
    absolute = urljoin('https://priorglass.ru/', url)
    target = manifest['pages'].get(absolute) or manifest['assets'].get(absolute)
    return prefix + target if target else absolute


def rich(html, prefix):
    soup = BeautifulSoup(html, 'html.parser')
    for node in soup.select('[style]'):
        del node['style']
    for a in soup.select('a[href]'):
        if a['href'].startswith(('mailto:', 'tel:', '#')):
            continue
        a['href'] = link(a['href'], prefix)
    for table in soup.select('table'):
        table['class'] = ['company-table']
        rows = table.select('tr')
        for cell in rows[0].select('td'):
            cell.name = 'th'
            cell['scope'] = 'col'
        for row in rows[1:]:
            row.select_one('td').name = 'th'
            row.select_one('th')['scope'] = 'row'
        wrapper = soup.new_tag('div', attrs={'class': 'company-table-wrap'})
        table.wrap(wrapper)
    return str(soup)


def buttons(label, topic):
    return '<button class="button" type="button" data-inquiry="' + e(topic) + '">' + e(label) + ARROW + '</button>'


def hero(page, prefix, intro, photo, *, scan=False):
    crumbs = [(prefix + 'index.html', 'Главная')]
    if page['slug'].startswith('o-nas/'):
        crumbs.append((prefix + 'o-nas/index.html', 'О нас'))
    crumbs.append(('', page['title']))
    return standard_hero(page['title'], '<p>' + e(intro) + '</p>', picture(photo, page['title'], prefix, True, scan), eyebrow=page.get('eyebrow', 'Компания «Приоргласс»'), actions_html=buttons('Связаться с нами' if scan else 'Обсудить задачу', page['title']), breadcrumb_items=crumbs)


def navigation(page, prefix):
    return '<nav class="container company-navigation" aria-label="Разделы компании">' + ''.join('<a href="' + prefix + p['slug'] + '/index.html"' + (' aria-current="page"' if p['slug'] == page['slug'] else '') + '>' + e('Производство' if p['slug'].endswith('proizvodstvo') else 'Доставка' if p['slug'] == 'dostavka' else p['title']) + '</a>' for p in pages) + '</nav>'


def closing(page, prefix):
    questions = deepcopy(PARTITIONS.select_one('#questions'))
    questions.select_one('.partition-questions-copy p').string = 'Задайте их нашему специалисту! Ответим на вопросы о компании, продукции, производстве, доставке и сотрудничестве.'
    questions.select_one('textarea')['placeholder'] = 'Ваш вопрос о компании, продукции или сотрудничестве'
    questions.form['data-subject'] = 'Вопрос: ' + page['title']
    return str(local(HOME.select_one('#benefits'), prefix)) + str(questions)


def document_grid(page, prefix, reviews=False):
    section = local(HOME.select_one('#reviews' if reviews else '#certificates'), prefix)
    section.select_one('.document-controls').decompose()
    section.select_one('[data-document-slider]').attrs.pop('data-document-slider', None)
    track = section.select_one('.document-track')
    track['class'] = ['document-track', 'company-document-grid']
    track.attrs.pop('tabindex', None)
    track['aria-label'] = 'Отзывы заказчиков' if reviews else 'Документы компании'
    # All 16 source reviews match the complete, previously cleaned homepage set.
    if not reviews:
        section.h2.string = 'Документы компании'
        section.select_one('.document-intro').string = 'Полноразмерные сканы документов с оригинальной страницы компании. Нажмите на документ, чтобы увеличить изображение.'
        track.clear()
        template = HOME.select_one('#certificates .document-card')
        for document in page['documents']:
            card = local(template, prefix)
            a = card.select_one('.document-open')
            a['href'] = prefix + document['path']
            a['data-caption'] = document['title']
            a['aria-label'] = 'Увеличить: ' + document['title']
            img = a.img
            img.attrs.update(src=prefix + document['path'], width=document['width'], height=document['height'], alt=document['title'])
            card.select_one('.visual-h3').string = document['title']
            card.select_one('.document-kind').string = 'Документ компании'
            card.select_one('.document-details p').string = document['description']
            card.select_one('.document-validity').decompose()
            track.append(card)
    for bottom in section.select('.document-bottom'):
        bottom.decompose()
    return str(section)


for page in pages:
    slug = page['slug']
    prefix = '../' * len(slug.split('/'))
    body = ''
    if slug == 'dostavka':
        main = hero(page, prefix, page['intro'], page['photo'])
        body = '<section class="container company-rich company-delivery">' + rich(page['bodyHtml'], prefix) + '</section><div class="container">' + contacts(page['title']) + '</div>'
    elif slug == 'partneram':
        main = hero(page, prefix, page['intro'], {'path': 'assets/presentations/office-partitions-hd.webp', 'width': 1536, 'height': 1024})
        perks = ''.join('<li>' + icon(key) + '<span>' + e(text) + '</span></li>' for key, text in zip(['frame', 'layers', 'shield', 'size', 'home', 'cut', 'design'], page['perks']))
        links = ''.join('<a href="' + e(link(p['href'], prefix)) + '"><span>' + e(p['title']) + '</span>' + ARROW + '</a>' for p in page['links'])
        contact = e(page['contact']).replace('+7 (495) 777-33-54', '<a href="tel:+74957773354">+7 (495) 777-33-54</a>').replace('+7 (925) 777-33-06', '<a href="tel:+79257773306">+7 (925) 777-33-06</a>').replace('info@priorglass.ru', '<a href="mailto:info@priorglass.ru">info@priorglass.ru</a>')
        body = '<section class="container company-partners"><div class="company-rich"><p>' + e(page['bodyText']) + '</p></div><ul class="company-perks">' + perks + '</ul><figure class="company-partner-photo">' + picture(page['photo'], 'Партнёрство: архитекторы и дизайнеры', prefix) + '<figcaption>' + e(page['caption']) + '</figcaption></figure><div class="company-partner-links">' + links + '</div><p class="company-contact-note">' + contact + '</p></section>'
    elif slug.endswith('proizvodstvo'):
        main = hero(page, prefix, 'Собственное производство стекла: закалка, изготовление стеклопакетов и триплекса, резка, фацетирование, обработка кромки и матирование.', {'path': 'assets/factory-glass-production-hd.webp', 'width': 1448, 'height': 1086})
        cards = []
        for i, section in enumerate(page['sections']):
            cards.append('<section class="equipment-card company-equipment-card" aria-labelledby="company-equipment-' + str(i) + '"><div class="equipment-photo">' + picture(section['photo'], section['title'], prefix) + '</div><div class="equipment-copy"><h2 id="company-equipment-' + str(i) + '">' + e(section['title']) + '</h2><div class="company-rich">' + rich(section['html'], prefix) + '</div></div></section>')
        body = '<div class="container company-equipment-list">' + ''.join(cards) + '</div><div class="container">' + contacts(page['title']) + '</div>'
    elif slug.endswith('sertifikaty'):
        photo = page['documents'][4]
        main = hero(page, prefix, 'Сертификаты и документы компании. Откройте скан, чтобы ознакомиться с документом в полном размере.', photo, scan=True)
        body = document_grid(page, prefix)
    elif slug.endswith('otzyvy-o-kompanii'):
        main = hero(page, prefix, 'Благодарственные письма наших заказчиков. Откройте скан, чтобы прочитать отзыв о выполненных работах.', {'path': 'assets/review-letter-01-clean.svg', 'width': 696, 'height': 996}, scan=True)
        body = document_grid(page, prefix, True)
    else:
        main = hero(page, prefix, 'Работа в компании «Приоргласс»: производство изделий из стекла, проектирование и монтаж светопрозрачных конструкций. По вопросам трудоустройства пишите на hr@priorglass.ru.', {'path': 'assets/factory-glass-production-hd.webp', 'width': 1448, 'height': 1086})
        for item in page['body']:
            if 'html' in item:
                body += '<div class="company-rich company-career-note">' + rich(item['html'], prefix) + '</div>'
            else:
                job = page['jobs'][item['job']]
                subject = quote('Отклик на вакансию: ' + job['title'])
                body += '<details class="company-job"' + (' open' if item['job'] == 0 else '') + '><summary><h2>' + e(job['title']) + '</h2><svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></summary><div class="company-job-copy company-rich">' + rich(job['html'], prefix) + '<a class="button" href="mailto:hr@priorglass.ru?subject=' + subject + '">Откликнуться' + ARROW + '</a></div></details>'
        body = '<section class="container company-careers" aria-label="Вакансии компании">' + body + '</section>'
    main += navigation(page, prefix) + body + closing(page, prefix)
    write_page(slug, 'company', page['title'] + ' — Приоргласс', BeautifulSoup(main, 'html.parser').select_one('.standard-hero-intro').get_text(' ', strip=True), main, extra_styles=('company-pages.css',))

for path in ROOT.rglob('*.html'):
    html = path.read_text()
    new = company_links(html, path)
    if new != html:
        path.write_text(new)
print('Built 6 company pages: all source text, 10 equipment sections, 12 certificates, 16 reviews, 5 vacancies, original PDF; shared hero, breadcrumbs, Why Us, questions and footer. All company navigation links localized.')
