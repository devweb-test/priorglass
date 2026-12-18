#!/usr/bin/env python3
"""Render imported glass-material pages with the transparent-glass template."""
from copy import deepcopy
import json
import re
from urllib.parse import urljoin,urlsplit
from product_components import ARROW,HOME,PARTITIONS,ROOT,contacts,e,fragment,heading,icon,local,write_page
from site_layout import standard_hero
DATA=json.loads((ROOT/'assets/glass-materials-content.json').read_text())
VISUALS=json.loads((ROOT/'assets/glass-materials-visuals.json').read_text())
MANIFEST=json.loads((ROOT/'asset-manifest.json').read_text())['pages']
ZOOM='<span class="glass-material-zoom" aria-hidden="true"><svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5M10.5 7.5v6m-3-3h6"/></svg></span>'
LEFT='<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5m7-7-7 7 7 7"/></svg>'
RIGHT='<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14m-7-7 7 7-7 7"/></svg>'

def visual_info(page,url):
 return VISUALS.get('pageContent',{}).get(page['slug'],{}).get(url,VISUALS['content'][url])

def photo_tag(info,alt,eager=False):
 return '<img src="../'+e(info['path'])+'" width="'+str(info['width'])+'" height="'+str(info['height'])+'" alt="'+e(alt)+'" loading="'+('eager' if eager else 'lazy')+'"'+(' fetchpriority="high"' if eager else '')+' decoding="async"/>'

def gallery_html(page,items=None,track_id='glass-material-track',captions=False):
 photos=[]
 for info in (page['_gallery_items'] if items is None else items):
  alt=info['alt']
  photo='<a class="glass-material-photo" href="../'+e(info['path'])+'" data-gallery="'+e(page['slug'])+'" data-caption="'+e(alt)+'" aria-label="Увеличить: '+e(alt)+'">'+photo_tag(info,alt)+ZOOM+'</a>'
  if captions:photo='<figure class="glass-material-item'+(' glass-material-sample' if page['slug']=='steklo/glasspan' else '')+'">'+photo+('<figcaption class="glass-material-caption">'+e(info['caption'])+'</figcaption>' if info.get('caption') else '')+'</figure>'
  photos.append(photo)
 if len(photos)<=3:
  return '<div class="glass-material-gallery" data-count="'+str(len(photos))+'">'+''.join(photos)+'</div>'
 track=track_id
 controls='<div class="project-controls glass-material-controls"><button type="button" data-material-dir="-1" aria-controls="'+track+'" aria-label="Предыдущие изображения">'+LEFT+'</button><button type="button" data-material-dir="1" aria-controls="'+track+'" aria-label="Следующие изображения">'+RIGHT+'</button></div>'
 return '<div class="glass-material-slider" data-material-slider role="region" aria-label="Изображения: '+e(page['title'])+'">'+controls+'<div class="glass-material-track" id="'+track+'" tabindex="0" aria-label="Галерея изображений">'+''.join(photos)+'</div></div>'

def body_html(html,page):
 node=fragment(html)
 def info_for(im):
  info=deepcopy(visual_info(page,im['data-source-image']));info['alt']=im.get('alt') or info.get('alt') or page['title'];return info
 def inline_photo(im):
  info=info_for(im);return fragment('<a class="glass-material-inline-photo" href="../'+e(info['path'])+'" data-gallery="'+e(page['slug'])+'" data-caption="'+e(info['alt'])+'" aria-label="Увеличить: '+e(info['alt'])+'">'+photo_tag(info,info['alt'])+'</a>').a
 if page.get('preserveSourceGalleries'):
  for original in list(node.select('.gallery')):
   items=[]
   for im in original.select('img[data-source-image]'):
    info=info_for(im);item=im.find_parent(class_='gallery-item');caption=item.select_one('figcaption,.gallery-caption') if item else None
    if caption:info['caption']=caption.get_text(' ',strip=True);info['alt']=info['caption'] or info['alt']
    items.append(info)
   if items:
    if page['_gallery_sequence']==0 and len(items)<3:
     items.extend(deepcopy(VISUALS.get('galleryFillers',{}).get(page['slug'],[]))[:3-len(items)])
    page['_gallery_sequence']+=1;original.replace_with(fragment(gallery_html(page,items,'glass-material-track-'+str(page['_gallery_sequence']),True)))
  for im in list(node.select('img[data-source-image]')):im.replace_with(inline_photo(im))
 original_images=list(node.select('img[data-source-image]'))
 inline_images=[im for im in original_images if im.get('data-glass-inline')]
 for im in inline_images:im.replace_with(inline_photo(im))
 original_images=[im for im in original_images if im not in inline_images]
 original_galleries=list(node.select('.gallery'))
 if original_images and not page['_gallery_added']:
  first=original_images[0];paragraph=first.find_parent('p');old_gallery=first.find_parent(class_='gallery');new_gallery=fragment(gallery_html(page))
  if paragraph:paragraph.insert_after(new_gallery)
  elif old_gallery:old_gallery.insert_before(new_gallery)
  else:first.insert_before(new_gallery)
  page['_gallery_added']=True
 elif not page.get('preserveSourceGalleries') and not page['_source_photo_count'] and not page['_gallery_added'] and page['_gallery_items']:
  first=node.find('p');new_gallery=fragment(gallery_html(page))
  if first:first.insert_after(new_gallery)
  else:node.append(new_gallery)
  page['_gallery_added']=True
 for im in original_images:im.decompose()
 for gallery in original_galleries:
  if gallery.get_text(strip=True):gallery.unwrap()
  else:gallery.decompose()
 for paragraph in list(node.select('p')):
  if not paragraph.get_text(strip=True) and not paragraph.find(['img','a','button']):paragraph.decompose()
 for placeholder in node.select('[data-glass-contact]'):placeholder.replace_with(fragment(contacts('Расчёт стоимости: '+page['title'])))
 # Nested tables in the old coloured-glass page are layout wrappers around six
 # real price tables. Remove only those layout wrappers, preserving every cell.
 for outer in list(node.select('table')):
  if outer.select_one('table'):
   layout_nodes=[el for el in outer.select('thead,tbody,tfoot,tr,th,td') if el.find_parent('table') is outer]
   outer.name='div';outer.attrs={'class':['glass-material-nested-tables']}
   for el in layout_nodes:el.unwrap()
 for i,table in enumerate(node.select('table')):
  table['class']=['product-price-table'];table['aria-label']=('Цены: ' if page.get('hasPrices',True) else 'Характеристики: ')+page['title']
  cols=max([sum(int(c.get('colspan',1)) for c in row.find_all(['td','th'],recursive=False)) for row in table.select('tr')],default=2)
  classes='product-price-table-wrap glass-material-table'+(' glass-material-table-wide' if cols>2 else '')
  legacy_anchor='priceGroup' not in page and not page.get('_price_added')
  wrap=fragment('<div class="'+classes+'" data-columns="'+str(cols)+'"'+(' id="glass-prices"' if legacy_anchor or page.get('priceAnchorOnTable') and not page.get('_price_added') else '')+(' tabindex="0" role="region" aria-label="Таблица: '+e(page['title'])+'"' if cols>2 else '')+'></div>').div;table.wrap(wrap);page['_price_added']=True
 for a in node.select('a[href]'):
  href=a['href'];parts=urlsplit(href)
  if parts.fragment=='callback':
   a.name='button';a.attrs={'class':['button','glass-material-consultation'],'type':'button','data-inquiry':'Консультация: '+page['title']};continue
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
 price_action='<a class="portfolio-intro-link" href="#glass-prices">Посмотреть цены</a>' if page.get('hasPrices',True) else '<button class="portfolio-intro-link glass-material-ask-price" type="button" data-inquiry="Узнать цены: '+e(page['title'])+'" aria-haspopup="dialog" aria-controls="inquiry-dialog">Узнать цены</button>'
 actions='<button class="button" type="button" data-inquiry="Расчёт стоимости: '+e(page['title'])+'">Рассчитать стоимость'+ARROW+'</button>'+price_action
 start=standard_hero(page['title'],'<p>'+e(page['lead'])+'</p>'+fact_html,photo_tag(photo,page['title'],True),eyebrow='Стекло от производителя',actions_html=actions,breadcrumb_items=page.get('breadcrumbItems') or [('../index.html','Главная'),('../steklo/index.html','Изготовление и продажа стекла'),('',page['title'])])
 groups=[];page['_price_added']=False;page['_gallery_added']=False;page['_gallery_items']=[];page['_gallery_sequence']=0
 for im in source.select('img[data-source-image]:not([data-glass-inline])'):
  info=deepcopy(visual_info(page,im['data-source-image']));info['alt']=im.get('alt') or info['alt'];page['_gallery_items'].append(info)
 page['_gallery_items'].extend(VISUALS.get('galleryExtras',{}).get(slug,[]))
 page['_source_photo_count']=len(source.select('img[data-source-image]:not([data-glass-inline])'))
 for i,group in enumerate(page['groups']):
  groups.append('<section class="section glass-material-section'+(' pale-section' if i%2 else '')+'"'+(' id="glass-prices"' if page.get('hasPrices') and page.get('priceGroup')==i and not page.get('priceAnchorOnTable') else '')+'><div class="container">'+(heading(group['heading']) if group['heading'] else '')+'<div class="partition-copy glass-material-copy">'+body_html(group['html'],page)+'</div></div></section>')
 if not source.select_one('[data-glass-contact]'):groups.append('<section class="container glass-material-discuss">'+contacts('Расчёт стоимости: '+page['title'])+'</section>')
 why=str(local(HOME.select_one('#benefits')))
 question=deepcopy(PARTITIONS.select_one('#questions'));question.select_one('.partition-questions-copy p').string='Задайте их нашему специалисту!';question.select_one('textarea')['placeholder']='Ваш вопрос: '+page['title'].lower();question.form['data-subject']='Вопрос: '+page['title']
 main=start+''.join(groups)+why+str(question)
 depth=len(slug.split('/'))
 if depth>1:main=str(local(fragment(main),'../'*(depth-1)))
 write_page(slug,'clear',page['title'],page['title'],main,extra_styles=('clear.css','glass-materials.css'),extra_scripts=('glass-materials.js',))
 print('Built',slug,'with',len(page['groups']),'source groups.')

if __name__=='__main__':
 import argparse
 parser=argparse.ArgumentParser();parser.add_argument('--slugs-file',type=str);args=parser.parse_args()
 selected={row['slug'] if isinstance(row,dict) else row for row in json.loads(open(args.slugs_file).read())} if args.slugs_file else None
 for page in DATA['pages']:
  if selected is None or page['slug'] in selected:build(page)
