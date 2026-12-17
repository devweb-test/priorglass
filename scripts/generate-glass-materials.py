#!/usr/bin/env python3
"""Render imported glass-material pages with the transparent-glass template."""
from copy import deepcopy
import json
from urllib.parse import urljoin,urlsplit
from product_components import ARROW,HOME,PARTITIONS,ROOT,contacts,e,fragment,heading,icon,local,write_page
from site_layout import standard_hero
DATA=json.loads((ROOT/'assets/glass-materials-content.json').read_text())
VISUALS=json.loads((ROOT/'assets/glass-materials-visuals.json').read_text())
MANIFEST=json.loads((ROOT/'asset-manifest.json').read_text())['pages']
ZOOM='<span class="glass-material-zoom" aria-hidden="true"><svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5M10.5 7.5v6m-3-3h6"/></svg></span>'

def photo_tag(info,alt,eager=False):
 return '<img src="../'+e(info['path'])+'" width="'+str(info['width'])+'" height="'+str(info['height'])+'" alt="'+e(alt)+'" loading="'+('eager' if eager else 'lazy')+'"'+(' fetchpriority="high"' if eager else '')+' decoding="async"/>'

def body_html(html,page):
 node=fragment(html)
 def image_link(im):
  source=im.get('data-source-image');info=VISUALS['content'][source];alt=im.get('alt') or info['alt'];return fragment('<a class="glass-material-photo" href="../'+e(info['path'])+'" data-gallery="'+e(page['slug'])+'" data-caption="'+e(alt)+'" aria-label="Увеличить: '+e(alt)+'">'+photo_tag(info,alt)+ZOOM+'</a>').a
 for gallery in list(node.select('.gallery')):
  photos=gallery.select('img');gallery.replace_with(fragment('<div class="glass-material-gallery" data-count="'+str(len(photos))+'">'+''.join(str(image_link(im)) for im in photos)+'</div>'))
 for im in list(node.select('img[data-source-image]')):im.replace_with(image_link(im))
 for placeholder in node.select('[data-glass-contact]'):placeholder.replace_with(fragment(contacts('Расчёт стоимости: '+page['title'])))
 for i,table in enumerate(node.select('table')):
  table['class']=['product-price-table'];table['aria-label']='Цены: '+page['title']
  wrap=fragment('<div class="product-price-table-wrap glass-material-table"'+(' id="glass-prices"' if not page.get('_price_added') else '')+'></div>').div;table.wrap(wrap);page['_price_added']=True
 for a in node.select('a[href]'):
  href=a['href'];parts=urlsplit(href)
  if parts.netloc in ['priorglass.ru','www.priorglass.ru']:
   key='https://priorglass.ru/'+parts.path.strip('/')+'/'
   if key in MANIFEST:a['href']='../'+MANIFEST[key]+('?' + parts.query if parts.query else '')+('#'+parts.fragment if parts.fragment else '')
 for n in node.select('[style]'):n.attrs.pop('style',None)
 for h in node.select('h3'):h.name='div';h['class']=['visual-h3']
 return str(node)

def build(page):
 slug=page['slug'];photo=VISUALS['hero'][slug];source=fragment(page['sourceCoreHtml']);first_price=source.select_one('tbody td:last-child').get_text(' ',strip=True)
 facts=[('size',{'armirovannoe-steklo':'4 и 6 мм','steklo/bezopasnoe-steklo':'4–12 мм','bronirovannoe-steklo':'Б2ХЛ · БР2 · БР3 · БР5'}[slug],'Позиции в прайсе'),('layers',first_price,'Цена по исходному прайсу')]
 fact_html='<ul class="clear-hero-facts">'+''.join('<li>'+icon(key)+'<span><span class="clear-hero-value">'+e(value)+'</span><small>'+e(label)+'</small></span></li>' for key,value,label in facts)+'</ul>'
 actions='<button class="button" type="button" data-inquiry="Расчёт стоимости: '+e(page['title'])+'">Рассчитать стоимость'+ARROW+'</button><a class="portfolio-intro-link" href="#glass-prices">Посмотреть цены</a>'
 start=standard_hero(page['title'],'<p>'+e(page['lead'])+'</p>'+fact_html,photo_tag(photo,page['title'],True),eyebrow='Стекло от производителя',actions_html=actions,breadcrumb_items=[('../index.html','Главная'),('../steklo/index.html','Изготовление и продажа стекла'),('',page['title'])])
 groups=[];page['_price_added']=False
 for i,group in enumerate(page['groups']):
  groups.append('<section class="section glass-material-section'+(' pale-section' if i%2 else '')+'"><div class="container">'+(heading(group['heading']) if group['heading'] else '')+'<div class="partition-copy glass-material-copy">'+body_html(group['html'],page)+'</div></div></section>')
 if not source.select_one('[data-glass-contact]'):groups.append('<section class="container glass-material-discuss">'+contacts('Расчёт стоимости: '+page['title'])+'</section>')
 why=str(local(HOME.select_one('#benefits')))
 question=deepcopy(PARTITIONS.select_one('#questions'));question.select_one('.partition-questions-copy p').string='Задайте их нашему специалисту!';question.select_one('textarea')['placeholder']='Ваш вопрос: '+page['title'].lower();question.form['data-subject']='Вопрос: '+page['title']
 main=start+''.join(groups)+why+str(question)
 depth=len(slug.split('/'))
 if depth>1:main=str(local(fragment(main),'../'*(depth-1)))
 write_page(slug,'clear',page['title'],page['title'],main,extra_styles=('clear.css','glass-materials.css'))
 print('Built',slug,'with',len(page['groups']),'source groups.')

if __name__=='__main__':
 for page in DATA['pages']:build(page)
