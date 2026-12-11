#!/usr/bin/env python3
"""Build static portfolio pages from the reviewed local project/image manifest.

Run: python3 scripts/generate-portfolio.py (requires beautifulsoup4).
Source metadata and original URLs: assets/portfolio-projects.json.
Shared header, footer and dialogs are taken from o-nas/index.html.
"""
from pathlib import Path
from urllib.parse import urlsplit
from copy import deepcopy
from html import escape
from runpy import run_path
import hashlib,json,re
from bs4 import BeautifulSoup
from site_layout import standard_hero, sync_page_layout

ROOT=Path(__file__).resolve().parents[1]
DATA=json.loads((ROOT/'assets/portfolio-projects.json').read_text())
PROJECTS=DATA['projects'];BY_SLUG={p['slug']:p for p in PROJECTS}
CHROME=BeautifulSoup((ROOT/'o-nas/index.html').read_text(),'html.parser')
WORKS=DATA['workTypes'];SECTORS=DATA['objectTypes']

def e(value):return escape(str(value),quote=True)
def icon(path):return '<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+path+'</svg>'
ZOOM=icon('<circle cx="10" cy="10" r="6.5"/><path d="m15 15 6 6M7 10h6m-3-3v6"/>')
PIN=icon('<path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.5"/>')
SEARCH=icon('<circle cx="10" cy="10" r="6.5"/><path d="m15 15 6 6"/>')
LEFT=icon('<path d="m15 5-7 7 7 7"/>');RIGHT=icon('<path d="m9 5 7 7-7 7"/>')

def version(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()[:12]
def params(project):return {p['label']:p['value'] for p in project['params']}
def photo(image,prefix,alt='',eager=False):
 return f'<img src="{prefix}{e(image["path"])}" width="{image["width"]}" height="{image["height"]}" alt="{e(alt)}" loading="{"eager" if eager else "lazy"}" decoding="async"'+(' fetchpriority="high"' if eager else '')+'/>'
def local_project(project,prefix):return prefix+'nashi-obekty/'+project['slug']+'/index.html'
def card(project,prefix,catalog=False):
 fields=params(project);address=fields.get('Адрес','');attrs=''
 if catalog:
  search=' '.join([project['title'],project['heading'],*fields.values(),SECTORS[project['sector']],*[WORKS[k] for k in project['works']]])
  attrs=f' data-project data-order="{project["order"]}" data-title="{e(project["title"])}" data-works="{e(" ".join(project["works"]))}" data-sector="{project["sector"]}" data-search="{e(search)}"'
 return f'''<article class="portfolio-card"{attrs}><a class="portfolio-card-link" href="{local_project(project,prefix)}"><span class="portfolio-card-picture">{photo(project['cover'],prefix,project['title'])}</span><div class="portfolio-card-copy"><span class="portfolio-card-sector">{e(SECTORS[project['sector']])}</span><h3>{e(project['title'])}</h3><p class="portfolio-card-summary">{e(project['summary'])}</p>{f'<span class="portfolio-card-address">{PIN}<span>{e(address)}</span></span>' if address else ''}<span class="portfolio-card-open">Подробнее об объекте</span></div></a></article>'''

def rewrite_chrome(node,prefix):
 for el in node.select('[href],[src]'):
  for attr in ['href','src']:
   value=el.get(attr)
   if not value:continue
   if value.startswith('../'):el[attr]=prefix+value[3:]
   if attr=='href':
    p=urlsplit(value)
    if (p.netloc in ['priorglass.ru','www.priorglass.ru'] or value.startswith('/nashi-obekty/')) and p.path.startswith('/nashi-obekty/'):
     path=p.path.strip('/')+'/index.html';el[attr]=prefix+path
   if el.get('aria-current')=='page':el.attrs.pop('aria-current',None)
 for link in node.select('a[href]'):
  if link['href']==prefix+'nashi-obekty/index.html' and link.find_parent(['header','nav']):link['aria-current']='page'
 return str(node)

def page(title,description,main,prefix,standard=False):
 head=deepcopy(CHROME.head)
 head.title.string=title+' — Приоргласс'
 head.select_one('meta[name=description]')['content']=description[:200]
 for el in head.select('link[href]'):
  if 'stylesheet' in el.get('rel',[]) and el['href'].split('/')[-1].split('?')[0] not in ['home.css','home-bright.css','home-enhancements.css','home-header.css']:el.decompose()
  else:el['href']=prefix+el['href'][3:]
 link=BeautifulSoup(f'<link rel="stylesheet" href="{prefix}assets/portfolio.css?v={version("assets/portfolio.css")}"/>','html.parser').link;head.append(link)
 parts=[]
 for child in CHROME.body.children:
  if not getattr(child,'name',None):continue
  if child.name=='main':parts.append(main)
  elif child.name=='script':continue
  else:
   node=deepcopy(child)
   if node.get('id')=='document-viewer':
    for t in node.find_all(string=True):
     t.replace_with(str(t).replace('Просмотр документа','Просмотр изображения').replace('Не удалось загрузить скан. Попробуйте открыть документ ещё раз.','Не удалось загрузить изображение. Попробуйте открыть его ещё раз.').replace('Нажмите на документ для увеличения','Нажмите на изображение для увеличения'))
   parts.append(rewrite_chrome(node,prefix))
 parts.append(f'<script defer src="{prefix}assets/interior-redesign.js?v={version("assets/interior-redesign.js")}"></script><script defer src="{prefix}assets/home-enhancements.js"></script><script defer src="{prefix}assets/portfolio.js?v={version("assets/portfolio.js")}"></script>')
 return '<!DOCTYPE html>\n<html lang="ru">'+str(head)+'<body class="bright-design portfolio-page'+(' standard-page' if standard else '')+'">\n'+'\n'.join(parts)+'\n</body></html>\n'

def catalog():
 prefix='../';feature=PROJECTS[0]
 chips='<button type="button" data-work="all" aria-pressed="true">Все работы</button>'+''.join(f'<button type="button" data-work="{key}" aria-pressed="false">{e(name)}</button>' for key,name in WORKS.items())
 options=''.join(f'<option value="{key}">{e(name)}</option>' for key,name in SECTORS.items())
 visual=f'<a class="portfolio-feature" href="{local_project(feature,prefix)}">{photo(feature["cover"],prefix,feature["title"],True)}<span class="portfolio-feature-copy"><span>Стоечно-ригельное остекление · 1 500 м²</span><strong>Черемушкинский рынок</strong></span></a>'
 intro=standard_hero('Наши объекты', '<p>Все наши работы: от стеклянных перегородок для офисов до остекления зданий. Фотографии выполненных проектов, технические решения и характеристики конструкций.</p>', visual, eyebrow='Портфолио', actions_html='<a class="portfolio-intro-link" href="#portfolio-catalog">Выбрать объект по виду работ</a>', title_id='portfolio-title')
 main=f'''<main id="main" data-page="nashi-obekty">{intro}<div class="portfolio-shell">
 <section id="portfolio-catalog" data-portfolio-catalog aria-label="Каталог объектов"><div class="portfolio-filter-area" hidden><div class="portfolio-work-filters" role="group" aria-label="Вид работ">{chips}</div><div class="portfolio-fields"><label for="project-search">Поиск по объектам<span class="portfolio-search">{SEARCH}<input id="project-search" type="search" placeholder="Название, адрес или работа" autocomplete="off"/></span></label><label for="project-sector">Тип объекта<select id="project-sector"><option value="all">Все типы объектов</option>{options}</select></label><label for="project-sort">Сортировка<select id="project-sort"><option value="original">В порядке каталога</option><option value="az">По названию: А–Я</option><option value="za">По названию: Я–А</option></select></label></div></div><div class="portfolio-result-bar" hidden><p data-result-count role="status" aria-live="polite" aria-atomic="true">137 объектов</p><button class="portfolio-reset" type="button" data-project-reset hidden>Сбросить фильтры</button></div><div class="portfolio-grid">{''.join(card(p,prefix,True) for p in PROJECTS)}</div><div class="portfolio-empty" hidden><h2>Объекты не найдены</h2><p>Попробуйте другое название, выберите другой тип объекта или сбросьте фильтры.</p><button class="portfolio-button" type="button" data-project-reset>Сбросить фильтры</button></div><div class="portfolio-more" hidden><button class="portfolio-button" type="button" data-project-more>Показать ещё</button></div></section></div></main>'''
 path=ROOT/'nashi-obekty/index.html';path.parent.mkdir(exist_ok=True);path.write_text(page('Наши объекты','Портфолио Приоргласс: остекление, стеклянные перегородки, ограждения и другие выполненные объекты. Поиск, фильтрация по работам и типу объекта, фотографии и характеристики.',main,prefix,standard=True))
 sync_page_layout(path)

def detail(project):
 prefix='../../';fields=params(project);slug=project['slug'];title=project['heading']
 labels=''.join(f'<a href="../index.html?work={key}#portfolio-catalog">{e(WORKS[key])}</a>' for key in project['works'])
 labels+=f'<a href="../index.html?type={project["sector"]}#portfolio-catalog">{e(SECTORS[project["sector"]])}</a>'
 photos=''.join(f'<a class="project-photo" href="{prefix}{im["path"]}" data-gallery="project-photos" data-caption="{e(project["title"])} — фото {i+1}" aria-label="Увеличить фотографию {i+1}: {e(project["title"])}" style="--photo-backdrop:url({prefix}{im["path"]})"'+(' hidden' if i else '')+'>'+photo(im,prefix,im['alt'],i==0)+f'<span class="project-photo-zoom">{ZOOM}</span></a>' for i,im in enumerate(project['photos']))
 thumbs=''.join(f'<button type="button" data-photo-index="{i}" aria-label="Показать фотографию {i+1}" aria-current="{"true" if not i else "false"}">{photo(im,prefix,"")}</button>' for i,im in enumerate(project['photos']))
 specs=''.join(f'<div><dt>{e(row["label"])}</dt><dd>{e(row["value"])}</dd></div>' for row in project['params'])
 description=project['description'] or [project['summary']]
 story=''.join(f'<p>{e(text)}</p>' for text in dict.fromkeys(description))
 related=[BY_SLUG[s] for s in project['related'] if s in BY_SLUG and s!=slug]
 if not related:
  related=[p for p in PROJECTS if p['slug']!=slug and any(k in project['works'] for k in p['works'])][:3]
 cert_titles=['Аудитор И. В. Перфилова','Аудитор В. Г. Султанов','Разрешение на знак соответствия','Область сертификации']
 certificates=''.join(f'<a class="project-certificate" data-gallery="portfolio-certificates" data-caption="{e(cert_titles[i])}" href="{prefix}{im["path"]}">{photo(im,prefix,cert_titles[i])}<span class="project-certificate-caption"><span>{e(cert_titles[i])}</span>{ZOOM}</span></a>' for i,im in enumerate(DATA['certificates']))
 main=f'''<main id="main"><div class="portfolio-shell"><nav class="portfolio-breadcrumbs" aria-label="Хлебные крошки"><a href="../../index.html">Главная</a><a href="../index.html">Наши объекты</a><span aria-current="page">{e(title)}</span></nav><header class="project-heading"><span class="eyebrow">ПОРТФОЛИО</span><h1>{e(title)}</h1><div class="project-labels">{labels}</div></header><div class="project-layout"><section class="project-gallery" data-project-gallery aria-label="Фотографии объекта"><div class="project-photo-track">{photos}</div><div class="project-gallery-footer" hidden><button type="button" data-photo-prev aria-label="Предыдущая фотография">{LEFT}</button><button type="button" data-photo-next aria-label="Следующая фотография">{RIGHT}</button></div><div class="project-thumbnails" aria-label="Выбор фотографии" hidden>{thumbs}</div></section><section class="project-spec" aria-labelledby="project-spec-title"><h2 id="project-spec-title">Технические характеристики</h2><dl>{specs}</dl><button type="button" class="portfolio-button is-light" data-inquiry="{e('Хочу так же: '+project['title'])}">Хочу так же</button></section></div><section class="project-story" aria-labelledby="project-story-title"><h2 id="project-story-title">О выполненных работах</h2><div>{story}</div></section><section class="project-related" aria-labelledby="related-title"><div class="portfolio-section-head"><h2 id="related-title">Другие объекты</h2><a href="../index.html">Все наши работы</a></div><div class="portfolio-grid">{''.join(card(p,prefix) for p in related)}</div></section></div><section class="project-certificates" aria-labelledby="project-cert-title"><div class="portfolio-shell"><h2 id="project-cert-title">Сертификаты</h2><p class="project-certificates-intro">Документы из портфолио компании. Нажмите на изображение для просмотра.</p><div class="project-certificate-grid">{certificates}</div></div></section><noscript><style>.project-photo-track{{aspect-ratio:auto}}.project-photo[hidden]{{display:block!important}}.project-photo{{height:auto;margin-bottom:16px}}.project-photo>img{{height:auto}}.project-photo-zoom{{display:none}}</style></noscript></main>'''
 path=ROOT/'nashi-obekty'/slug/'index.html';path.parent.mkdir(parents=True,exist_ok=True);path.write_text(page(title,project['summary'],main,prefix))
 sync_page_layout(path)

if __name__ == '__main__':
 import sys
 catalog()
 if '--catalog-only' not in sys.argv:
  for project in PROJECTS:detail(project)
  run_path(str(ROOT/'scripts/sync-certificates.py'))['sync_certificates']()
 print('Built portfolio index' + ('.' if '--catalog-only' in sys.argv else f' and {len(PROJECTS)} project pages.'))
