#!/usr/bin/env python3
"""Build the partition page from retained source content and homepage components.

Requires beautifulsoup4. After changing shared footer/CSS run sync-footer.py.
"""
from pathlib import Path
from copy import deepcopy
from html import escape
import json,hashlib
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parents[1]
DATA=json.loads((ROOT/'assets/partitions-content.json').read_text())
HOME=BeautifulSoup((ROOT/'index.html').read_text(),'html.parser')
PROJECTS=json.loads((ROOT/'assets/portfolio-projects.json').read_text())['projects']
BY_SLUG={p['slug']:p for p in PROJECTS}
def e(t):return escape(str(t),quote=True)
def fragment(html):return BeautifulSoup(html,'html.parser')
def icon(paths):return '<svg class="icon" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+paths+'</svg>'
ICONS={
'pane': '<rect x="5" y="4" width="22" height="24" rx="2"/><path d="M16 4v24M20 15v4M9 10l3-3M9 15l8-8"/>',
'frame':'<rect x="4" y="4" width="24" height="24" rx="2"/><path d="M4 13h24M16 4v24M21 19v4M8 9l2-2"/>',
'price':'<path d="M10 26V6h7a6 6 0 0 1 0 12H7m0 5h13"/>',
'calendar':'<rect x="4" y="6" width="24" height="23" rx="3"/><path d="M10 3v6m12-6v6M4 13h24m-18 6h3m6 0h3m-12 5h3m6 0h3"/>',
'care':'<path d="M8 7h15v4H8zM15 11v17M6 17l-2 2 2 2m20-5 2 2-2 2M21 3l1-2m4 5 2-1"/>',
'install':'<rect x="3" y="4" width="14" height="23" rx="2"/><path d="m23 14-9 10 3 3 9-10M21 7a6 6 0 0 0 7 7l-4-4 3-3-4-4a6 6 0 0 0-2 4M7 9h6"/>',
'life':'<circle cx="16" cy="16" r="12"/><path d="M16 8v9l6 3M5 5l3 2M27 5l-3 2"/>',
'light':'<path d="M7 27 23 7m-12 13-1-8c0-6 10-10 17-9 1 7-3 17-9 17Zm4-5h8"/>',
'shield':'<path d="m16 3 11 4v8c0 8-11 14-11 14S5 23 5 15V7Z"/><path d="m10 16 4 4 8-9"/>',
'design':'<path d="M17 4a12 12 0 1 0 0 24h2c3 0 4-4 2-6-2-2-1-4 2-4h2c7 0 5-14-8-14Z"/><circle cx="10" cy="12" r="1"/><circle cx="17" cy="9" r="1"/><circle cx="23" cy="12" r="1"/><circle cx="8" cy="19" r="1"/>',
'function':'<rect x="3" y="4" width="10" height="24" rx="2"/><rect x="19" y="4" width="10" height="24" rx="2"/><path d="M8 11v10m16-10v10m-9-5h2m-3 7 2 2 2-2m-4-14 2-2 2 2"/>',
'admin':'<path d="M3 28h26M6 28V12h20v16M4 12l12-9 12 9M11 16v8m5-8v8m5-8v8"/>',
'airport':'<path d="m3 17 11-2 6-10 3 1-3 10 8 4-1 3-9-2-4 6-2-1 1-7-8 1ZM3 29h26"/>',
'bank':'<path d="m3 11 13-8 13 8ZM5 28h22M8 14v10m8-10v10m8-10v10M4 25h24"/>',
'hotel':'<path d="M4 28V5h24v23M10 5v23m-6-9h24M15 10h4m4 0h1m-9 5h4m4 0h1m-9 12v-5h8v5"/>',
'office':'<path d="M4 28h24M7 28V8l10-4v24m0-14 8-4v18M11 11h2m-2 5h2m-2 5h2m8-5h1m-1 5h1"/>',
'beauty':'<circle cx="8" cy="24" r="4"/><circle cx="24" cy="24" r="4"/><path d="m11 21 15-17M21 21 6 4m9 12 2-2"/>',
'health':'<rect x="4" y="8" width="24" height="21" rx="2"/><path d="M11 8V3h10v5M12 17h8m-4-4v8M9 25h2m10 0h2"/>',
'education':'<path d="m2 12 14-8 14 8-14 8Zm5 4v8c5 4 13 4 18 0v-8m5-4v12"/>',
'mfc':'<circle cx="12" cy="9" r="4"/><circle cx="24" cy="10" r="3"/><path d="M4 25v-3a8 8 0 0 1 16 0v3m2-8a6 6 0 0 1 6 6v2M3 29h26"/>'}
def ico(key):return icon(ICONS[key])
def boxed(key):return '<span class="partition-icon">'+ico(key)+'</span>'
def local(node):
 node=deepcopy(node)
 for el in node.select('[href],[src]'):
  for attr in ['href','src']:
   v=el.get(attr)
   if v and not v.startswith(('#','/','http:','https:','tel:','mailto:','data:')):el[attr]='../'+v
 return node

def section_head(title,eyebrow=''):
 return '<div class="section-head"><div>'+('<span class="eyebrow">'+e(eyebrow)+'</span>' if eyebrow else '')+'<h2>'+e(title)+'</h2></div></div>'

hero=local(HOME.select_one('.hero'))
hero.select_one('.hero-intro>p').clear();hero.select_one('.hero-intro>p').append(fragment('<span>Перегородки</span> для ваших идей.'))
hero.select_one('.hero-visual img').attrs.update({'src':'../assets/partitions/type-08.webp','width':'2240','height':'1500','alt':'Каркасные стеклянные перегородки в офисном пространстве'})
hero.h1.clear();hero.h1.append(fragment('Стеклянные<br/>перегородки <span>в Москве</span>'))
hero.select_one('.hero-copy>p').string=DATA['intro']
hero.select_one('.hero-actions [data-inquiry]')['data-inquiry']='Расчёт стоимости стеклянных перегородок'
hero.select_one('.hero-options').clear()
for key,title,small in [('pane','Цельностеклянные','больше света и пространства'),('frame','Каркасные','зонирование офиса и дома')]:
 hero.select_one('.hero-options').append(fragment(f'<button type="button" data-inquiry="{e(title+" перегородки")}">{ico(key)}<span>{e(title)}<small>{e(small)}</small></span></button>'))
hero.select_one('.hero-aside .aside-icon').clear();hero.select_one('.hero-aside .aside-icon').append(fragment(ico('pane')))
hero.select_one('.hero-aside p').string='Для офиса, дома и коммерческих интерьеров. Подберём конструкцию и рассчитаем стоимость изготовления и монтажа.'
hero.select_one('.hero-aside>a')['href']='#partition-prices';hero.select_one('.hero-aside>a').string='Посмотреть виды и цены'
hero.select_one('.hero-aside .button')['data-inquiry']='Расчёт стоимости стеклянных перегородок'
intro='''<section class="section container"><div class="partition-intro-grid">'''+''.join(f'<article class="partition-intro-card">{boxed(key)}<h3>{title}</h3><p>{e(text)}</p></article>' for key,title,text in zip(['pane','design'],['Зонирование пространства','Дизайн интерьера'],DATA['introPoints']))+'</div></section>'
price_paras=fragment(DATA['sections'][0]['html']).find_all('p',recursive=False)
cards=[]
for row in DATA['types']:
 im=row['photo'];cards.append(f'''<article class="partition-type"><a class="partition-type-photo" href="{e(row['href'])}"><img src="../{im['path']}" width="{im['width']}" height="{im['height']}" alt="{e(row['title'])}" loading="lazy" decoding="async"/></a><div class="partition-type-copy"><h3><a href="{e(row['href'])}">{e(row['title'])}</a></h3><div class="partition-type-specs"><div>{ico('price')}<p>{row['priceHtml']}</p></div><div>{ico('calendar')}<p>{e(row['deadline'])}</p></div></div><button class="button" type="button" data-inquiry="{e('Заказать: '+row['title'])}">Заказать</button></div></article>''')
prices='<section class="section pale-section" id="partition-prices"><div class="container">'+section_head(DATA['sections'][0]['title'],'ВЫБЕРИТЕ СВОЁ РЕШЕНИЕ')+'<div class="partition-copy partition-price-intro">'+str(price_paras[0])+'</div><div class="partition-type-grid">'+''.join(cards)+'</div><div class="partition-copy partition-price-notes">'+''.join(str(p) for p in price_paras[1:])+'</div></div></section>'
editorial=[]
for i,row in enumerate(DATA['sections'][1:]):
 content=fragment(row['html']);first=content.find('p');first.extract()
 more='<details class="partition-more"><summary><span class="more-closed">Читать подробнее</span><span class="more-open">Свернуть текст</span>'+icon('<path d="m9 12 7 7 7-7"/>')+'</summary><div class="partition-more-copy">'+str(content)+'</div></details>'
 editorial.append('<section class="section container"><div class="partition-editorial"><div><span class="eyebrow">'+['КОНСТРУКЦИИ И МАТЕРИАЛЫ','РЕШЕНИЯ ДЛЯ ИНТЕРЬЕРА','ПРОИЗВОДСТВО ПОД КЛЮЧ'][i]+'</span><h2>'+e(row['title'])+'</h2></div><div class="partition-copy'+(' partition-text-panel' if i==1 else '')+'">'+str(first)+more+'</div></div></section>')
projects=local(HOME.select_one('#projects'));track=projects.select_one('.projects-track');track.clear();template=HOME.select_one('#projects .project-card')
slugs=['gnutaya-peregorodka','ul-3-ya-rybinskaya-d-18-str-4','kashirskoe-shosse-d-31','ofis-promsvyazbanka','tss-peregorodki-fora-bank','razdvizhnye-alyuminievye-peregorodki','sports-ru','karkaska-stomatologiya-shhelkunchik','tselnosteklyannye-i-karkasnye-peregorodki','bts-7-one']
for slug in slugs:
 p=BY_SLUG[slug];assert 'partitions' in p['works'];card=local(template);card['href']='../nashi-obekty/'+slug+'/index.html';im=card.select_one('img');photo=p['photos'][0];im.attrs.update({'src':'../'+photo['path'],'alt':p['title'],'width':photo['width'],'height':photo['height']});card.h3.string=p['title'];card.select_one('.project-number').string='СТЕКЛЯННЫЕ ПЕРЕГОРОДКИ';values={r['label']:r['value'] for r in p['params']};card.select_one('p').string=values.get('Адрес','Изготовление и монтаж перегородок');track.append(card)
projects.select_one('a.all-projects')['href']='../nashi-obekty/index.html?work=partitions#portfolio-catalog'
certificates=local(HOME.select_one('#certificates'));reviews=local(HOME.select_one('#reviews'))
# The compact certificate rollback is specific to the homepage.
if 'certificates-compact' in certificates.get('class',[]):
 certificates['class'].remove('certificates-compact')
 for el in certificates.select('[href],[src]'):
  for attr in ['href','src']:
   if 'certificate-04-home.svg' in el.get(attr,''):el[attr]='../assets/certificate-04-clean.svg'
 certificates.select('.document-details h3')[-1].string='Декларация — стеклопакеты'
# Keep partition-page customer letters alongside the homepage's review collection.
review_template=reviews.select_one('.document-card')
for row in DATA['reviews']:
 card=deepcopy(review_template);a=card.select_one('a');a['href']='../'+row['path'];a['data-caption']=row['title'];a['aria-label']='Увеличить отзыв: '+row['title'];card.h3.string=row['title'];im=card.select_one('img');im.attrs.update({'src':'../'+row['path'],'alt':row['alt'],'width':'1654','height':'2338'});reviews.select_one('.document-track').append(card)
advantages='<section class="section pale-section" id="partition-advantages"><div class="container">'+section_head('Преимущества использования перегородок','ПРОДУМАНО ДЛЯ ВАШЕГО ПРОСТРАНСТВА')+'<p class="partition-feature-intro">У перегородок, как цельностеклянных, так и каркасных, есть множество преимуществ:</p><div class="partition-feature-grid">'+''.join(f'<article class="partition-feature">{boxed(key)}<h3>{e(label)}</h3></article>' for key,label in zip(['price','care','install','life','light','shield','design','function'],DATA['advantages']))+'</div></div></section>'
process=local(HOME.select_one('#process'));process.select_one('.process-tabs').decompose();process.select_one('#process-1').decompose();panel=process.select_one('#process-0');panel.attrs.pop('aria-labelledby',None);panel.attrs.pop('role',None);process.select_one('.section-aside p').clear();process.select_one('.section-aside p').append(fragment('От первого звонка до готовой перегородки.<br/>Производство, доставка и монтаж.'))
why=local(HOME.select_one('#benefits'))
applications='<section class="section container" id="partition-applications">'+section_head('Сферы применения перегородок из стекла','ДЛЯ ЖИЗНИ И БИЗНЕСА')+'<div class="partition-applications">'+''.join(f'<article class="partition-application">{boxed(key)}<h3>{e(label)}</h3></article>' for key,label in zip(['admin','airport','bank','hotel','office','beauty','health','education','mfc'],DATA['applications']))+'</div></section>'
faq='<section class="section container" id="partition-faq">'+section_head('Вопрос-ответ','ПОЛЕЗНО ЗНАТЬ')+'<div class="partition-faq-list">'+''.join(f'<details class="partition-faq"><summary>{e(row["question"])}</summary><div class="partition-copy">{row["answer"]}</div></details>' for row in DATA['faqs'])+'</div></section>'
clients=local(HOME.select_one('.clients-section'))
form=deepcopy(HOME.select_one('#inquiry-form'));form['id']='questions-form';form.select_one('.form-status')['class']=['questions-status'];form.select_one('textarea')['placeholder']='Ваш вопрос о перегородках, размерах или монтаже'
questions='<section class="partition-questions" id="questions"><div class="container partition-questions-grid"><div class="partition-questions-copy"><span class="eyebrow">МЫ НА СВЯЗИ</span><h2>Остались вопросы?</h2><p>Задайте их нашему специалисту! Поможем выбрать перегородки, обсудим размеры и монтаж, подготовим расчёт.</p><a href="tel:+74957773354">+7 (495) 777-33-54</a></div><div class="partition-questions-form">'+str(form)+'</div></div></section>'
main='<main id="main" data-page="steklyannye-peregorodki"><nav class="container partition-breadcrumbs" aria-label="Хлебные крошки"><a href="../index.html">Главная</a><span aria-current="page">Стеклянные перегородки</span></nav>'+str(hero)+intro+prices+''.join(editorial)+str(projects)+str(certificates)+str(reviews)+advantages+str(process)+str(why)+applications+faq+str(clients)+questions+'</main>'
head=deepcopy(HOME.head)
for script in head.select('script'):script.decompose()
head.title.string='Стеклянные перегородки в Москве — изготовление и монтаж | Приоргласс'
head.select_one('meta[name=description]')['content']='Стеклянные перегородки от производителя: 26 видов конструкций, цены и сроки изготовления. Проектирование, производство и монтаж в Москве. Фотографии выполненных объектов.'
for tag in head.select('link[href]'):tag['href']='../'+tag['href']
for name in ['partitions.css']:
 version=hashlib.sha256((ROOT/'assets'/name).read_bytes()).hexdigest()[:12];head.append(fragment(f'<link rel="stylesheet" href="../assets/{name}?v={version}"/>'))
body=[]
for child in HOME.body.children:
 if not getattr(child,'name',None):continue
 if child.name=='main':body.append(main)
 else:body.append(str(local(child)))
for name in ['home.js','home-enhancements.js','partitions.js']:
 version=hashlib.sha256((ROOT/'assets'/name).read_bytes()).hexdigest()[:12];body.append(f'<script defer src="../assets/{name}?v={version}"></script>')
(ROOT/'steklyannye-peregorodki/index.html').write_text('<!DOCTYPE html>\n<html lang="ru">'+str(head)+'<body class="bright-design partitions-page">\n'+'\n'.join(body)+'\n</body></html>\n')
print('Built partition page: 26 product types, 10 partition projects, 21 reviews, 5 certificates, 33 clients.')
