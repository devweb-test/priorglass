#!/usr/bin/env python3
"""Render original ribbed-glass content with the shared tempered-glass design."""
from copy import deepcopy
import json
from product_components import ARROW, HOME, PARTITIONS, ROOT, contacts, e, fragment, hero, icon, local, projects, write_page

data = json.loads((ROOT / 'assets/ribbed-content.json').read_text())
visuals = {}

def update_photos(section, group):
    for photo, replacement in zip(section.select('img'), visuals[group]):
        photo.attrs.update({'src': '../' + replacement['path'], 'width': replacement['width'], 'height': replacement['height']})
        photo.attrs.pop('srcset', None)
        photo.attrs.pop('sizes', None)
source = fragment(data['sourceMainHtml']).main
sections = source.find_all('section', recursive=False)


def styled(node):
    node = deepcopy(node)
    for el in node.select('[style]'):
        el.attrs.pop('style', None)
    for h in node.select('h3'):
        h.name = 'div'
        h['class'] = list(dict.fromkeys(h.get('class', []) + ['visual-h3']))
    for el in node.select('[class]'):
        values = []
        for value in el.get('class', []):
            if value == 'section__eyebrow':
                value = 'eyebrow'
            elif value == 'section__head':
                value = 'tempered-section-head'
            elif value in ['section--soft', 'section--blue']:
                value = 'pale-section'
            elif value == 'benefit' or value.startswith('benefit__'):
                value = 'tempered-' + value
            elif value.startswith('equipment-'):
                value = 'tempered-' + value
            values.append(value)
        el['class'] = list(dict.fromkeys(values))
    for anchor in node.select('a[href="#calculator"]'):
        if 'media-card__link' in anchor.get('class', []):
            anchor['class'] = ['button', 'tempered-type-calculate']
            anchor.append(fragment(ARROW))
    for heading in node.select('h2'):
        if not heading.get('id'):
            original = next(section for section in sections if section.h2 and section.h2.get_text() == heading.get_text())
            heading['id'] = 'tempered-heading-' + str(sections.index(original))
    return node


origin_hero = sections[0]
photo = origin_hero.img
start = fragment(hero(
    origin_hero.h1.get_text(' ', strip=True), 'Рифлёное<br/><span>стекло</span>',
    origin_hero.select_one('.hero__lead').get_text(' ', strip=True),
    ''.join(str(p) for p in origin_hero.select('.hero__copy>p')[1:]),
    {'path': photo['src'].removeprefix('../'), 'width': int(photo['width']), 'height': int(photo['height'])},
    'tempered', 'prices'))
start.select_one('.hero-aside p').string = 'Изготовим рифлёное стекло по вашим размерам и чертежам. Подберём рисунок, цвет и обработку кромки.'
start.select_one('.hero-options').clear()
for key, title, small in [('size', 'Изготовление по размерам', 'резка и обработка кромки'), ('design', 'Фактура задаёт рисунок и приватность', 'все отверстия и обработка выполняются до закалки')]:
    start.select_one('.hero-options').append(fragment('<button type="button" data-tempered-calculator>' + icon(key) + '<span>' + title + '<small>' + small + '</small></span></button>'))
start.select_one('.hero-aside>a').string = 'Посмотреть цены'
start.select_one('.hero-aside .aside-icon').clear()
start.select_one('.hero-aside .aside-icon').append(fragment(icon('shield')))
start.select_one('.partition-breadcrumbs').a.insert_after(fragment('<a href="https://priorglass.ru/steklo/" class="tempered-breadcrumb-parent">Изготовление и продажа стекла</a>'))
facts = deepcopy(origin_hero.select_one('.hero__facts'))
facts['class'] = ['container', 'tempered-facts']
badge = deepcopy(origin_hero.select_one('.hero__badge'))
badge['class'] = ['tempered-production-badge']
badge.strong.string = 'Собственное производство'
badge.span.string = 'изготовление по чертежам и размерам'
start.select_one('.hero-aside').append(badge)

types = styled(sections[1])
# Imported source photographs retain their native resolution.
for row, value in zip(types.select('.tempered-type-calculate'), ['Прозрачное рифлёное', 'Матовое рифлёное', 'Цветное рифлёное']):
    row['data-tempered-type'] = value
products = styled(sections[2])
# Original source images.
prices = styled(sections[3])
prices.select_one('table')['class'] = ['tempered-price-table']
prices.select_one('.price-table-wrap')['class'] = ['tempered-price-table-wrap']
for card in prices.select('.price-card'):
    thickness = card.select_one('.price-card__thickness').get_text(' ', strip=True)
    card.append(fragment('<button type="button" class="tempered-price-select" data-tempered-thickness="' + e(thickness) + '" aria-label="Рассчитать стекло толщиной ' + e(thickness) + '"><span>Рассчитать</span></button>'))
for button in prices.select('[data-tempered-thickness]'):
    if button['data-tempered-thickness'] not in ['4 мм','6 мм']:
        del button['data-tempered-thickness']; button['data-tempered-calculator']=''
calculator = styled(sections[4])
form = calculator.form
form['action'] = '#'
form.attrs.pop('enctype', None)
for hidden in form.select('input[type=hidden]'): hidden.decompose()
form.select_one('.calculator__captcha').decompose()
form.select_one('textarea')['maxlength'] = '3000'
form.select_one('[name=client_fio]').attrs.update({'autocomplete': 'name', 'maxlength': '100'})
form.select_one('[name=client_telephone]').attrs.update({'autocomplete': 'tel', 'maxlength': '25'})
form.select_one('[type=submit]')['class'] = ['button']
form.select_one('[type=submit]').append(fragment(ARROW))
form.select_one('.calculator__status')['role'] = 'status'
technology = styled(sections[5])
technology.select_one('.process-steps')['class'] = ['tempered-technology-steps']
for li, key in zip(technology.select('li'), ['design', 'cut', 'layers']):
    li.span.replace_with(fragment('<span class="partition-icon">' + icon(key) + '</span>'))
equipment_source = styled(sections[6])
equipment = fragment('<section class="section equipment-section" id="equipment"><div class="container"><div class="section-head"><div>' + str(equipment_source.select_one('.eyebrow')) + str(equipment_source.h2) + '</div><div class="section-aside">' + str(equipment_source.select_one('.section__lead')) + '</div></div><div class="equipment-grid"></div></div></section>')
for original in equipment_source.select('.tempered-equipment-card'):
    equipment.select_one('.equipment-grid').append(fragment('<article class="equipment-card"><div class="equipment-photo">' + str(original.img) + '</div><div class="equipment-copy">' + str(original.select_one('.visual-h3')) + str(original.p) + '<span class="equipment-fact">' + e(original.select_one('.tempered-equipment-card__fact').get_text(' ', strip=True)) + '</span></div></article>'))
benefits = styled(sections[7])
benefits['id'] = 'ribbed-properties'
processing = styled(sections[8])
# Reuse matching high-resolution processing imagery.
applications = styled(sections[9])
for row, key in zip(applications.select('.application'), ['facade', 'home', 'furniture', 'frame', 'car', 'shield']):
    row.insert(0, fragment('<span class="partition-icon">' + icon(key) + '</span>'))

project_rows = []
for row in sections[10].select('.examples-work-item'):
    title = row.select_one('.location-desc a')
    slug = title['href'].rstrip('/').split('/')[-2] if title['href'].endswith('index.html') else title['href'].rstrip('/').split('/')[-1]
    project_rows.append({'slug': slug, 'title': title.get_text(' ', strip=True), 'location': row.select_one('.location-city').get_text(' ', strip=True)})
work = fragment(projects(project_rows))
for card, row in zip(work.select('.project-card'), project_rows):
    card.select_one('p').string = row['location']
# Business-focused copy with the original reviewer names and photographs.
review_data = json.loads((ROOT / 'assets/ribbed-reviews.json').read_text())
assert review_data['kind'] == 'editorial-examples'
review_cards = []
for row, original in zip(review_data['items'], sections[11].select('.reviews-item'), strict=True):
    photo = deepcopy(original.img)
    photo.attrs.update({'alt': '', 'aria-hidden': 'true', 'loading': 'lazy', 'decoding': 'async'})
    author = original.select_one('.reviews-author-name').get_text(' ', strip=True)
    review_cards.append('<article class="tempered-review"><p>' + e(row['text']) + '</p><div class="tempered-review-author">' + str(photo) + '<strong>' + e(author) + '</strong></div></article>')
reviews = '<section class="section pale-section" id="reviews"><div class="container"><div class="section-head"><div><span class="eyebrow">' + e(review_data['label']) + '</span><h2>' + e(review_data['title']) + '</h2></div><div class="project-controls"><button type="button" data-tempered-review="-1" aria-label="Предыдущий отзыв">←</button><button type="button" data-tempered-review="1" aria-label="Следующий отзыв">→</button></div></div><div class="tempered-review-track" tabindex="0" aria-label="' + e(review_data['title']) + '">' + ''.join(review_cards) + '</div></div></section>'
clients = local(HOME.select_one('.clients-section'))
certificates = local(HOME.select_one('#certificates'))
certificates.select_one('.document-intro').string = sections[13].select_one('.tg-slider-note').get_text(' ', strip=True)
certificate_track = certificates.select_one('.document-track')
certificate_template = deepcopy(certificate_track.select_one('.document-card'))
certificate_track.clear()
for original in sections[13].select('.bxslider>li'):
    card = deepcopy(certificate_template)
    title = original.select_one('.certificate-caption strong').get_text(' ', strip=True)
    caption = original.select_one('.certificate-open img')['alt']
    card.a['href'] = original.select_one('.certificate-open')['href']
    card.a['data-caption'] = caption
    card.a['aria-label'] = 'Увеличить: ' + caption
    card.img.attrs.update(original.img.attrs)
    card.select_one('.visual-h3').string = title
    card.select_one('.document-kind').string = caption.split('—')[0].strip()
    card.select_one('.document-details p').decompose()
    text = original.select_one('.certificate-caption').get_text(' ', strip=True)
    card.select_one('.document-validity').string = text.removeprefix(title).strip()
    certificate_track.append(card)

process = local(HOME.select_one('#process'))
process.select_one('.process-tabs').decompose()
process.select_one('#process-0').decompose()
panel = process.select_one('#process-1')
for name in ['hidden', 'role', 'aria-labelledby']:
    panel.attrs.pop(name, None)
process.select_one('.section-aside p').string = sections[14].select_one('.section__lead').get_text(' ', strip=True)
process.select_one('.process-title').decompose()
for extra_item in process.select('.process-steps>li')[len(sections[14].select('.work-step')):]: extra_item.decompose()
for item, row in zip(process.select('.process-steps>li'), sections[14].select('.work-step')):
    p = item.p
    p.clear()
    p.append(fragment('<strong>' + e(row.strong.get_text(' ', strip=True)) + '</strong><span class="tempered-work-description">' + e(row.find('span').get_text(' ', strip=True)) + '</span>'))
faq_source = sections[15]
faq = '<section class="section pale-section" id="faq"><div class="container"><div class="tempered-section-head"><span class="eyebrow">Полезная информация</span><h2>Вопросы и ответы</h2><p class="section__lead">' + e(faq_source.select_one('.section__lead').get_text(' ', strip=True)) + '</p></div><div class="partition-faq-list">' + ''.join('<details class="partition-faq"' + (' open' if row.select_one('.faq-question').get('aria-expanded') == 'true' else '') + '><summary>' + e(row.select_one('.faq-question>span').get_text(' ', strip=True)) + '</summary><div class="partition-copy">' + row.select_one('.faq-answer__inner').decode_contents() + '</div></details>' for row in faq_source.select('.faq-item')) + '</div></div></section>'
questions = deepcopy(PARTITIONS.select_one('#questions'))
questions.select_one('.partition-questions-copy p').string = sections[4].select_one('.section__lead').get_text(' ', strip=True)
questions.select_one('textarea')['placeholder'] = 'Ваш вопрос о рифлёном стекле, обработке или заказе'
questions.form['data-subject'] = 'Вопрос о рифлёном стекле'
main = str(start) + str(facts) + str(types) + str(products) + str(prices) + '<div class="container">' + contacts('Консультация по рифлёному стеклу') + '</div>' + str(calculator) + str(technology) + '<div class="container">' + contacts('Изготовление рифлёного стекла') + '</div>' + str(equipment) + str(benefits) + str(processing) + str(applications) + str(work) + reviews + str(clients) + str(certificates) + str(process) + faq + str(local(HOME.select_one('#benefits'))) + str(questions)
write_page('riflenoe-steklo', 'tempered', 'Рифлёное стекло', 'Рифлёное стекло', main, extra_styles=('tempered.css','ribbed.css'), extra_scripts=('ribbed.js',))
path = ROOT / 'riflenoe-steklo/index.html'
page = fragment(path.read_text())
page.body['class'].append('ribbed-page')
for label in page.select('.eyebrow'):
    text = label.get_text(' ', strip=True)
    label.string = text[:1].upper() + text[1:].lower()
for button in page.select('.hero [data-inquiry],.floating-calculator,.footer-project [data-inquiry]'):
    button.attrs.pop('data-inquiry', None)
    button['data-tempered-calculator'] = ''
path.write_text('<!DOCTYPE html>\n' + str(page.html) + '\n')
print('Built ribbed glass: all 16 source sections, 8 price cards, full calculator, 10 projects, 3 editorial review examples and 5 certificates.')
