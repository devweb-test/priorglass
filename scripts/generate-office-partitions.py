#!/usr/bin/env python3
"""Import office partitions in the established glass-partition page design."""
from copy import deepcopy
import json,re
from product_components import ARROW,HOME,PARTITIONS,PROJECTS,ROOT,contacts,e,fragment,heading,image,local,more,projects,write_page
from site_layout import breadcrumbs
D=json.loads((ROOT/'assets/office-partitions-content.json').read_text())

def discuss(topic):
    # The contact strip uses the same component as other product pages.
    return '<div class="product-page office-project-contact">'+contacts(topic)+'</div>'

def copy_html(html):
    node=fragment(html)
    for tag in node.select('strong,b'):tag.unwrap()
    return str(node)

hero=deepcopy(PARTITIONS.select_one('.hero'))
hero.select_one('.site-breadcrumbs').replace_with(fragment(breadcrumbs([('../index.html','Главная'),('../steklyannye-peregorodki/index.html','Стеклянные перегородки'),('',D['title'])],True)))
hero.h1.clear();hero.h1.append(fragment('Офисные<br/><span>перегородки</span>'))
hero.select_one('.hero-visual>img').attrs.update(src='../'+D['hero']['path'],width=D['hero']['width'],height=D['hero']['height'],alt='Стеклянные перегородки в современном офисе')
intro=fragment(D['introHtml']);intro_paragraphs=intro.find_all('p',recursive=False)
hero.select_one('.hero-copy>p').string=re.split(r'(?<=[.!?])\s+',intro_paragraphs[0].get_text(' ',strip=True))[0]
hero.select_one('.hero-actions [data-inquiry]')['data-inquiry']='Расчёт стоимости офисных перегородок'
hero.select_one('.hero-aside .button')['data-inquiry']='Расчёт стоимости офисных перегородок'
hero.select_one('.hero-aside p').string='Подберём офисные перегородки, рассчитаем стоимость изготовления и монтажа.'
hero.select_one('.hero-aside>a')['href']='#office-prices'
for button,label in zip(hero.select('.hero-options button'),['Цельностеклянные','Каркасные']):button['data-inquiry']='Офисные перегородки: '+label
hero.select('.hero-options small')[0].string='для разграничения пространства'
hero.select('.hero-options small')[1].string='для переговорных комнат и кабинетов'

source_price=fragment(D['sections'][0]['html']);first=source_price.find('p').extract();source_table=source_price.table;source_table['class']=['product-price-table'];source_table['role']='table';source_table['aria-labelledby']='office-prices-title'
for th in source_table.select('th'):th['scope']='col';th['role']='columnheader'
for tr in source_table.select('tr'):tr['role']='row'
for td in source_table.select('td'):td['role']='cell'
source_table.wrap(fragment('<div class="product-price-table-wrap office-price-table-wrap"></div>').div)
cards=[]
for row in D['types']:
    cards.append('<article class="partition-type"><a class="partition-type-photo" href="'+e(row['href'])+'">'+image(row['photo'],row['title'])+'</a><div class="partition-type-copy"><div class="visual-h3"><a href="'+e(row['href'])+'">'+e(row['title'])+'</a></div><div class="partition-type-specs"><div><p>'+row['priceHtml']+'</p></div><div><p>'+e(row['deadline'])+'</p></div></div><button class="button" type="button" data-inquiry="'+e('Заказать офисные перегородки: '+row['title'])+'">Заказать'+ARROW+'</button></div></article>')
prices='<section class="section pale-section" id="office-prices"><div class="container">'+heading(D['sections'][0]['title'],'Выберите своё решение','office-prices-title')+'<div class="partition-copy partition-price-intro">'+str(first)+'</div><div class="partition-type-grid">'+''.join(cards)+'</div><div class="partition-copy office-price-notes">'+str(source_price)+'</div>'+discuss('Расчёт стоимости офисных перегородок')+'</div></section>'

keys=['frame','shield','design'];labels=['Зонирование пространства','Комфорт в работе','Дизайн интерьера']
# These visual labels do not change the source's heading hierarchy.
from product_components import icon
introduction='<section class="section container" id="office-introduction"><div class="partition-intro-grid office-intro-grid">'+''.join('<article class="partition-intro-card"><span class="partition-icon">'+icon(key)+'</span><div class="visual-h3">'+e(label)+'</div><div class="partition-copy">'+str(p)+'</div></article>' for key,label,p in zip(keys,labels,intro_paragraphs))+'</div></section>'

def editorial(index,section_id,eyebrow,closing=''):
    row=D['sections'][index]
    return '<section class="section container" id="'+section_id+'"><div class="partition-editorial"><div><span class="eyebrow">'+e(eyebrow)+'</span><h2>'+e(row['title'])+'</h2></div><div class="partition-copy">'+copy_html(row['html'])+'</div></div>'+closing+'</section>'
order=editorial(1,'office-custom','Конструкции и материалы')
advantages='<section class="section pale-section" id="office-advantages"><div class="container">'+heading(D['sections'][2]['title'],'Продумано для вашего пространства')+'<div class="partition-copy">'+copy_html(D['sections'][2]['html'])+'</div><div class="office-advantages-original-title visual-h3">'+e(D['advantagesTitle'])+'</div><p class="partition-feature-intro">'+e(D['advantagesIntro'])+'</p><div class="partition-feature-grid">'+''.join('<article class="partition-feature"><span class="partition-icon">'+(ROOT/row['icon']).read_text()+'</span><div class="visual-h3">'+e(row['title'])+'</div></article>' for row in D['advantages'])+'</div></div></section>'
manufacturer=editorial(3,'office-manufacturer','Производство под ключ',discuss('Офисные перегородки от производителя'))

portfolio=fragment(projects(D['projects'],filter_work='partitions'))
for card,slug in zip(portfolio.select('.project-card'),D['projects']):
    row=PROJECTS[slug];assert 'partitions' in row['works'] and (row['sector']=='offices' or 'офис' in row['title'].lower())
    photo=max(row['photos'],key=lambda p:p['width']/p['height'])
    card.img.attrs.update(src='../'+photo['path'],width=photo['width'],height=photo['height'],alt=row['title'])
    card.select_one('.project-number').string='ОФИСНЫЕ ПЕРЕГОРОДКИ'
portfolio.select_one('.all-projects')['href']='../nashi-obekty/index.html?work=partitions&type=offices#portfolio-catalog'
certificates=str(local(HOME.select_one('#certificates')))
process=deepcopy(PARTITIONS.select_one('#process'))
assert process.select_one('#process-0') and not process.select_one('#process-1') and not process.select_one('.process-tabs')
why=str(local(HOME.select_one('#benefits')))
clients=str(local(HOME.select_one('.clients-section')))
questions=deepcopy(PARTITIONS.select_one('#questions'))
questions.select_one('.partition-questions-copy p').string='Задайте их нашему специалисту!'
questions.select_one('textarea')['placeholder']='Ваш вопрос об офисных перегородках, размерах или монтаже'
questions.form['data-subject']='Вопрос об офисных перегородках'
reviews = (
    '<section class="section pale-section" id="office-reviews"><div class="container">'
    '<div class="section-head"><div><span class="eyebrow">Опыт наших заказчиков</span><h2>'
    + e(D['reviewsTitle'])
    + '</h2></div><div class="project-controls">'
    '<button type="button" data-office-review-dir="-1" aria-label="Предыдущий отзыв">←</button>'
    '<button type="button" data-office-review-dir="1" aria-label="Следующий отзыв">→</button>'
    '</div></div><div class="office-review-track" tabindex="0" role="region" aria-label="'
    + e(D['reviewsTitle']) + '">'
    + ''.join(
        '<article class="office-review-card"><p>' + e(row['text'])
        + '</p><div class="office-review-author"><img class="office-review-avatar" src="../'
        + e(row['avatar']['path']) + '" width="' + str(row['avatar']['width'])
        + '" height="' + str(row['avatar']['height']) + '" alt="' + e(row['name'])
        + '" loading="lazy" decoding="async"/><div class="office-review-author-name">'
        + e(row['name']) + '</div></div></article>' for row in D['reviews']
    )
    + '</div></div></section>'
)
main=str(hero)+prices+introduction+order+advantages+manufacturer+str(portfolio)+certificates+reviews+str(process)+why+clients+str(questions)
write_page('ofisnye-peregorodki','office-partitions',D['title'],'',main,extra_styles=('office-partitions.css',),extra_scripts=('office-partitions.js',))
# The glass-partition page is the visual reference; avoid product-page card overrides.
path=ROOT/'ofisnye-peregorodki/index.html';html=path.read_text();html=html.replace('class="bright-design partitions-page product-page office-partitions-page"','class="bright-design partitions-page office-partitions-page"');path.write_text(html)
print('Built office partitions: 14 original offers and deadlines, 4 source H2 and full prose/table, 8 advantages, 7 source reviews, 8 real office projects, shared certificates/process/Why Us/clients/Questions/contact strips.')
