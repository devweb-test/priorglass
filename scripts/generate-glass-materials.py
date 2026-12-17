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
LEFT='<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5m7-7-7 7 7 7"/></svg>'
RIGHT='<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14m-7-7 7 7-7 7"/></svg>'

def photo_tag(info,alt,eager=False):
 return '<img src="../'+e(info['path'])+'" width="'+str(info['width'])+'" height="'+str(info['height'])+'" alt="'+e(alt)+'" loading="'+('eager' if eager else 'lazy')+'"'+(' fetchpriority="high"' if eager else '')+' decoding="async"/>'

def gallery_html(page):
 photos=[]
 for info in page['_gallery_items']:
  alt=info['alt']
  photos.append('<a class="glass-material-photo" href="../'+e(info['path'])+'" data-gallery="'+e(page['slug'])+'" data-caption="'+e(alt)+'" aria-label="Увеличить: '+e(alt)+'">'+photo_tag(info,alt)+ZOOM+'</a>')
 if len(photos)<=3:
  return '<div class="glass-material-gallery" data-count="'+str(len(photos))+'">'+''.join(photos)+'</div>'
 track='glass-material-track'
 controls='<div class="project-controls glass-material-controls"><button type="button" data-material-dir="-1" aria-controls="'+track+'" aria-label="Предыдущие изображения">'+LEFT+'</button><button type="button" data-material-dir="1" aria-controls="'+track+'" aria-label="Следующие изображения">'+RIGHT+'</button></div>'
 return '<div class="glass-material-slider" data-material-slider role="region" aria-label="Изображения: '+e(page['title'])+'">'+controls+'<div class="glass-material-track" id="'+track+'" tabindex="0" aria-label="Галерея изображений">'+''.join(photos)+'</div></div>'

def body_html(html,page):
 node=fragment(html)
 original_images=list(node.select('img[data-source-image]'))
 original_galleries=list(node.select('.gallery'))
 if original_images and not page['_gallery_added']:
  first=original_images[0];paragraph=first.find_parent('p');old_gallery=first.find_parent(class_='gallery');new_gallery=fragment(gallery_html(page))
  if paragraph:paragraph.insert_after(new_gallery)
  elif old_gallery:old_gallery.insert_before(new_gallery)
  else:first.insert_before(new_gallery)
  page['_gallery_added']=True
 for im in original_images:im.decompose()
 for gallery in original_galleries:
  if gallery.get_text(strip=True):gallery.unwrap()
  else:gallery.decompose()
 for paragraph in list(node.select('p')):
  if not paragraph.get_text(strip=True) and not paragraph.find(['img','a','button']):paragraph.decompose()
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
 slug=page['slug'];photo=VISUALS['hero'][slug];source=fragment(page['sourceCoreHtml'])
 facts=[(row['icon'],row['value'],row['label']) for row in page['heroFacts']]
 fact_html='<ul class="clear-hero-facts">'+''.join('<li>'+icon(key)+'<span><span class="clear-hero-value">'+e(value)+'</span><small>'+e(label)+'</small></span></li>' for key,value,label in facts)+'</ul>'
 actions='<button class="button" type="button" data-inquiry="Расчёт стоимости: '+e(page['title'])+'">Рассчитать стоимость'+ARROW+'</button><a class="portfolio-intro-link" href="#glass-prices">Посмотреть цены</a>'
 start=standard_hero(page['title'],'<p>'+e(page['lead'])+'</p>'+fact_html,photo_tag(photo,page['title'],True),eyebrow='Стекло от производителя',actions_html=actions,breadcrumb_items=[('../index.html','Главная'),('../steklo/index.html','Изготовление и продажа стекла'),('',page['title'])])
 groups=[];page['_price_added']=False;page['_gallery_added']=False;page['_gallery_items']=[]
 for im in source.select('img[data-source-image]'):
  info=deepcopy(VISUALS['content'][im['data-source-image']]);info['alt']=im.get('alt') or info['alt'];page['_gallery_items'].append(info)
 page['_gallery_items'].extend(VISUALS.get('galleryExtras',{}).get(slug,[]))
 for i,group in enumerate(page['groups']):
  groups.append('<section class="section glass-material-section'+(' pale-section' if i%2 else '')+'"><div class="container">'+(heading(group['heading']) if group['heading'] else '')+'<div class="partition-copy glass-material-copy">'+body_html(group['html'],page)+'</div></div></section>')
 if not source.select_one('[data-glass-contact]'):groups.append('<section class="container glass-material-discuss">'+contacts('Расчёт стоимости: '+page['title'])+'</section>')
 why=str(local(HOME.select_one('#benefits')))
 question=deepcopy(PARTITIONS.select_one('#questions'));question.select_one('.partition-questions-copy p').string='Задайте их нашему специалисту!';question.select_one('textarea')['placeholder']='Ваш вопрос: '+page['title'].lower();question.form['data-subject']='Вопрос: '+page['title']
 main=start+''.join(groups)+why+str(question)
 depth=len(slug.split('/'))
 if depth>1:main=str(local(fragment(main),'../'*(depth-1)))
 write_page(slug,'clear',page['title'],page['title'],main,extra_styles=('clear.css','glass-materials.css'),extra_scripts=('glass-materials.js',))
 print('Built',slug,'with',len(page['groups']),'source groups.')

if __name__=='__main__':
 for page in DATA['pages']:build(page)
