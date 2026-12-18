#!/usr/bin/env python3
"""Render source aluminium content inside the existing glazing page template."""
from copy import deepcopy
import hashlib,json
from pathlib import Path
from bs4 import BeautifulSoup as B
from product_components import ROOT,ARROW,e,fragment,icon,local
from site_layout import breadcrumbs,sync_page_layout
D=json.loads((ROOT/'assets/aluminium-glazing-content.json').read_text());REF=B((ROOT/'osteklenie-zdanij/index.html').read_text(),'html.parser');P={p['slug']:p for p in json.loads((ROOT/'assets/portfolio-projects.json').read_text())['projects']}
def photo(path):
 from PIL import Image
 with Image.open(ROOT/path) as im:return dict(path=path,width=im.width,height=im.height)
def image(info,alt,eager=False):
 return '<img src="../'+e(info['path'])+'" width="'+str(info['width'])+'" height="'+str(info['height'])+'" alt="'+e(alt)+'" loading="'+('eager' if eager else 'lazy')+'"'+(' fetchpriority="high"' if eager else '')+' decoding="async"/>'
def photo_block(info,alt,cls='partition-type-photo',extra=''):
 return '<div class="'+cls+'">'+image(info,alt)+extra+'</div>'
def heading(title,eyebrow=''):
 return '<div class="section-head"><div>'+('<span class="eyebrow">'+e(eyebrow)+'</span>' if eyebrow else '')+'<h2>'+e(title)+'</h2></div></div>'
def order(title,label='Заказать'):
 return '<button class="button" type="button" data-inquiry="'+e('Алюминиевое остекление: '+title)+'">'+label+ARROW+'</button>'
def price_html(price):
 prefix,value=price.split('от ',1);return '<p>'+e(prefix+'от ')+'<b>'+e(value)+'</b></p>'
hero=deepcopy(REF.select_one('main>.hero'));hero.select_one('.site-breadcrumbs').replace_with(fragment(breadcrumbs([('../index.html','Главная'),('../osteklenie-zdanij/index.html','Остекление зданий'),('',D['title'])],True)))
hero.h1.clear();hero.h1.append(fragment('Алюминиевое<br/><span>остекление</span>'))
intro=B(D['intro'][0],'html.parser').get_text(' ',strip=True);lead,sep,rest=intro.partition('. ');hero.select_one('.hero-copy>p').string=lead+sep.strip();hero.select_one('.glazing-hero-more').decompose()
hero.select_one('.hero-visual').clear();hero.select_one('.hero-visual').append(fragment(image(photo('assets/aluminium/alyuminievoe-osteklenie-hero-hd.webp'),'Алюминиевое остекление здания',True)))
for button in hero.select('[data-inquiry]'):button['data-inquiry']='Расчёт стоимости алюминиевого остекления'
hero.select_one('.hero-aside>a')['href']='#aluminium-prices'
thermal=[]
for i,row in enumerate(D['types']):
 thermal_icon=str(REF.select('.hero-options button svg')[1 if i==0 else 0]);symbol='<span class="aluminium-thermal-symbol" aria-hidden="true">'+thermal_icon+'</span>'
 thermal.append('<article class="aluminium-thermal '+('aluminium-thermal-cold' if i==0 else 'aluminium-thermal-warm')+'">'+photo_block(row['photo'],row['title'],'aluminium-thermal-photo',symbol)+'<div class="aluminium-thermal-copy"><div class="visual-h3">'+e(row['title'])+'</div><p>'+e(row['description'])+'</p><a class="portfolio-intro-link" href="'+e(row['href'])+'">Подробнее'+ARROW+'</a></div></article>')
window_paths=['dvuhstvorchatoe-okno-hd','trehstvorchatoe-okno-hd','p-obraznyj-balkon-hd','uglovoj-balkon-hd','osteklenie-lodzhii-hd','balkon-kabluk-hd'];windows=[]
for row,name in zip(D['windows'],window_paths):
 windows.append('<article class="partition-type">'+photo_block(photo('assets/aluminium/'+name+'.webp'),row['title'],'partition-type-photo aluminium-window-photo')+'<div class="partition-type-copy"><div class="visual-h3">'+e(row['title'])+'</div><div class="partition-type-specs">'+price_html(row['price'])+'</div>'+order(row['title'])+'</div></article>')
consult=deepcopy(REF.select_one('.glazing-consult'))
prices='<section class="section pale-section" id="aluminium-prices"><div class="container">'+heading(D['priceTitle'],'Решения для вашего проекта')+'<div class="partition-copy aluminium-intro">'+D['priceIntro']+'</div><div class="aluminium-thermal-grid">'+''.join(thermal)+'</div><div class="partition-type-grid aluminium-windows">'+''.join(windows)+'</div>'+str(consult)+'</div></section>'
profiles=[]
for i,row in enumerate(D['profiles']):
 key='aluminium-profile-'+str(i+1)
 table='<table class="aluminium-properties" aria-label="Характеристики профиля '+e(row['title'])+'"><tbody>'+''.join('<tr><th scope="row">'+e(k)+'</th><td>'+e(v)+'</td></tr>' for k,v in row['properties'])+'</tbody></table>'
 advantages='<ul>'+''.join('<li>'+e(a)+'</li>' for a in row['advantages'])+'</ul>'
 tabs='<div class="aluminium-profile-tabs" data-aluminium-tabs><div class="aluminium-tab-list" role="tablist" aria-label="Информация о профиле '+e(row['title'])+'">'+''.join('<button type="button" class="aluminium-tab" role="tab" id="'+key+'-'+name+'-tab" aria-controls="'+key+'-'+name+'" aria-selected="'+('true' if j==0 else 'false')+'" tabindex="'+('0' if j==0 else '-1')+'">'+label+'</button>' for j,(name,label) in enumerate([('properties','Характеристики'),('advantages','Преимущества')]))+'</div><div role="tabpanel" id="'+key+'-properties" aria-labelledby="'+key+'-properties-tab" tabindex="0">'+table+'</div><div role="tabpanel" id="'+key+'-advantages" aria-labelledby="'+key+'-advantages-tab" tabindex="0" hidden>'+advantages+'</div></div>'
 details='<details class="partition-more"><summary><span class="more-closed">Подробнее</span><span class="more-open">Свернуть</span><svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></summary><div class="partition-more-copy partition-copy">'+tabs+'</div></details>'
 improved=photo('assets/aluminium/'+Path(row['photo']['path']).stem+'-hd.webp')
 profiles.append('<article class="partition-type aluminium-profile">'+photo_block(improved,row['photo']['alt'],'partition-type-photo aluminium-profile-photo')+'<div class="partition-type-copy"><div class="visual-h3">'+e(row['title'])+'</div><div class="partition-type-specs">'+price_html(row['price'])+'</div>'+order(row['title'],'Получить консультацию')+details+'</div></article>')
profiles='<section class="section container" id="aluminium-profiles">'+heading(D['profileTitle'],'Профильные системы')+'<div class="partition-copy aluminium-intro">'+''.join(D['profileIntro'])+'</div><div class="partition-type-grid aluminium-profile-grid">'+''.join(profiles)+'</div></section>'
apps_paths=[P['zhk-beregovoj-glavstroj']['photos'][0]['path'],'assets/aluminium/alyuminievoe-osteklenie-hero-hd.webp','assets/aluminium/promyshlennoe-osteklenie-hd.webp',P['chastnyj-dom-v-d-nizimiha']['photos'][0]['path'],'assets/glass-catalog/greenhouse-hd.webp','assets/glass-materials/catalog/vitrinnoe-steklo-primenenie-1.webp','assets/office-partitions/frameless-hd.webp']
apps=[]
def application_label(text):
 text=text.strip().rstrip(';').rstrip();return text[:1].upper()+text[1:]
application_list=fragment(D['applicationList'])
for li in application_list.select('li'):li.string=application_label(li.get_text(' ',strip=True))
for row,path in zip(D['applications'],apps_paths):apps.append('<article class="partition-application aluminium-application">'+photo_block(photo(path),row['photo']['alt'],'aluminium-application-photo')+'<div class="visual-h3">'+e(application_label(row['title']))+'</div></article>')
applications='<section class="section pale-section" id="glazing-applications"><div class="container">'+heading(D['applicationTitle'],'Для жизни и бизнеса')+'<div class="partition-copy">'+'<p>'+e(rest)+'</p>'+D['intro'][1]+D['applicationIntro']+str(application_list)+D['applicationAfter']+'</div><div class="partition-applications aluminium-application-grid">'+''.join(apps)+'</div></div></section>'
keys=['frame','shield','bend','fire','size','wash','seal','drill'];advantages='<section class="section container" id="aluminium-advantages">'+heading(D['advantageTitle'],'Практично и надолго')+'<div class="partition-copy aluminium-intro">'+D['advantageIntro']+'</div><div class="partition-feature-grid aluminium-advantages">'+''.join('<article class="partition-feature"><span class="partition-icon">'+icon(key)+'</span><p>'+e(text)+'</p></article>' for key,text in zip(keys,D.get('advantageDisplay',D['advantages'])))+'</div></section>'
related='<section class="section pale-section" id="aluminium-related"><div class="container">'+heading(D['relatedTitle'],'Больше возможностей')+'<div class="glazing-related-grid">'+''.join('<a href="'+e(row['href'])+'"><span>'+e(row['title'])+'</span>'+ARROW+'</a>' for row in D['related'])+'</div></div></section>'
# These blocks are cloned from the rendered reference without changing content,
# markup, form fields or behaviour.
shared=''.join(str(deepcopy(REF.select_one(selector))) for selector in ['#projects','#certificates','#reviews','#process','#benefits','#glazing-calculation','.clients-section','#questions'])
main=fragment('<main id="main" data-page="'+D['slug']+'">'+str(hero)+prices+profiles+applications+advantages+related+shared+'</main>').main
page=deepcopy(REF);page.main.replace_with(main);page.body['class'].append('aluminium-page');page=local(page,'../')
page.head.append(fragment('<link rel="canonical" href="'+e(D['source'])+'"/>'))
style='aluminium.css';version=hashlib.sha256((ROOT/'assets'/style).read_bytes()).hexdigest()[:12];page.head.append(fragment('<link rel="stylesheet" href="../../assets/'+style+'?v='+version+'"/>'))
version=hashlib.sha256((ROOT/'assets/aluminium.js').read_bytes()).hexdigest()[:12];page.body.append(fragment('<script defer src="../../assets/aluminium.js?v='+version+'"></script>'))
output=ROOT/D['slug']/'index.html';output.parent.mkdir(parents=True,exist_ok=True);output.write_text('<!DOCTYPE html>\n'+str(page.html)+'\n');sync_page_layout(output)
print('Built aluminium glazing with 6 configurations, 9 complete profile cards, 7 applications and 8 unchanged shared blocks.')
