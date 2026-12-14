#!/usr/bin/env python3
"""Build the complete original article catalogue with topic navigation and search."""
from copy import deepcopy
import json
from product_components import ROOT, HOME, PARTITIONS, ARROW, e, local, write_page
from site_layout import standard_hero
from site_links import company_links

data = json.loads((ROOT / 'assets/articles-content.json').read_text())
topics = {t['id']: t for t in data['topics']}


def image(photo, alt, eager=False):
    return '<img src="../' + e(photo['path']) + '" width="' + str(photo['width']) + '" height="' + str(photo['height']) + '" alt="' + e(alt) + '" loading="' + ('eager" fetchpriority="high' if eager else 'lazy" decoding="async') + '"/>'


def count_label(number):
    tail = number % 100
    word = 'статья' if number % 10 == 1 and tail != 11 else 'статьи' if number % 10 in (2, 3, 4) and tail not in (12, 13, 14) else 'статей'
    return str(number) + ' ' + word


hero = standard_hero('Статьи', '<p>О стекле, светопрозрачных конструкциях и проектных решениях. Выберите тему или найдите материал по названию — от свойств стекла до остекления коммерческих пространств.</p>', image(data['heroPhoto'], 'Образцы архитектурного стекла и оконного профиля', True), eyebrow='Знания и практика', actions_html='<a class="button" href="#articles-catalog">Найти статью' + ARROW + '</a>')
theme_cards = []
for topic in data['topics']:
    theme_cards.append('<a class="article-theme" href="?topic=' + topic['id'] + '#articles-catalog" data-article-theme="' + topic['id'] + '">' + image(topic['photo'], topic['title']) + '<div class="article-theme-copy"><div class="visual-h3">' + e(topic['title']) + '</div><p>' + e(topic['description']) + '</p><span>' + count_label(topic['count']) + ARROW + '</span></div></a>')
themes = '<section class="container article-themes" aria-labelledby="article-themes-title"><div class="section-head"><div><span class="eyebrow">По интересам и задачам</span><h2 id="article-themes-title">Выберите тему</h2></div></div><div class="article-theme-grid">' + ''.join(theme_cards) + '</div></section>'

chips = '<button type="button" data-article-topic="all" aria-pressed="true">Все темы<span>' + str(len(data['articles'])) + '</span></button>' + ''.join('<button type="button" data-article-topic="' + t['id'] + '" aria-pressed="false">' + e(t['title']) + '<span>' + str(t['count']) + '</span></button>' for t in data['topics'])
years = sorted({a['isoDate'][:4] for a in data['articles']}, reverse=True)
filters = '<div class="article-filter-area" hidden><div class="article-topic-filters" role="group" aria-label="Тематика статей">' + chips + '</div><form class="article-filter-form" role="search"><label for="article-search">Поиск по названию<input id="article-search" name="q" type="search" placeholder="Например, триплекс или офисные перегородки" autocomplete="off"/></label><label for="article-year">Год публикации<select id="article-year" name="year"><option value="all">Все годы</option>' + ''.join('<option value="' + y + '">' + y + '</option>' for y in years) + '</select></label><label for="article-sort">Порядок статей<select id="article-sort" name="sort"><option value="newest">Сначала новые</option><option value="oldest">Сначала старые</option><option value="title">По названию: А–Я</option></select></label></form><div class="article-results"><p role="status" aria-live="polite" aria-atomic="true" data-article-count>' + count_label(len(data['articles'])) + '</p><button type="button" data-article-reset hidden>Сбросить фильтры</button></div></div>'
cards = []
for article in data['articles']:
    cards.append('<article class="article-card" data-article-card data-topics="' + ' '.join(article['topics']) + '" data-date="' + article['isoDate'] + '" data-order="' + str(article['order']) + '" itemscope itemtype="https://schema.org/Article"><a class="article-card-image" href="' + e(article['source']) + '" tabindex="-1" aria-hidden="true">' + image(article['photo'], article['title']) + '</a><div class="article-card-copy"><div class="article-card-meta"><span>' + e(topics[article['primaryTopic']]['title']) + '</span><time datetime="' + article['isoDate'] + '" itemprop="datePublished">' + article['date'] + '</time></div><div class="visual-h3" itemprop="headline"><a href="' + e(article['source']) + '" itemprop="url">' + e(article['title']) + '</a></div><a class="article-read" href="' + e(article['source']) + '" aria-label="' + e('Читать: ' + article['title']) + '">Читать статью' + ARROW + '</a></div></article>')
catalog = '<section class="container articles-catalog" id="articles-catalog" data-article-catalog aria-labelledby="articles-catalog-title"><div class="section-head"><div><span class="eyebrow">Полезные материалы</span><h2 id="articles-catalog-title">Все статьи</h2></div></div>' + filters + '<div class="article-grid">' + ''.join(cards) + '</div><div class="article-empty" hidden><div class="visual-h3">Статьи не найдены</div><p>Попробуйте другое название, тему или год публикации.</p><button type="button" data-article-reset>Сбросить фильтры</button></div><div class="article-more" hidden><button class="button" type="button" data-article-more>Показать ещё' + ARROW + '</button></div></section>'
questions = deepcopy(PARTITIONS.select_one('#questions'))
questions.select_one('.partition-questions-copy p').string = 'Поможем разобраться в видах стекла, обработке и вариантах конструкций. Расскажите о вашей задаче — подберём решение.'
questions.select_one('textarea')['placeholder'] = 'Ваш вопрос о стекле, обработке или конструкциях'
questions.form['data-subject'] = 'Вопрос из раздела «Статьи»'
main = hero + themes + catalog + str(local(HOME.select_one('#benefits'))) + str(questions)
write_page('stat-i', 'articles', 'Статьи о стекле, остеклении и стеклянных конструкциях — Приоргласс', 'Каталог статей компании «Приоргласс»: стеклянные перегородки, фасады, стеклопакеты, зеркала и обработка стекла. Тематические разделы и поиск материалов.', main, extra_styles=('articles.css',), extra_scripts=('articles.js',))
for path in ROOT.rglob('*.html'):
    html = path.read_text()
    new = company_links(html, path)
    if html != new:
        path.write_text(new)
print('Built the original catalogue: 215 titles, dates and article links; 9 thematic sections, filters/search/year/sorting, shared hero, Why Us, Questions and footer; article index links localized across all pages.')
