#!/usr/bin/env python3
"""Build About from retained company content and the shared standard-page layout."""
from copy import deepcopy
import json
from product_components import HOME, PARTITIONS, ROOT, local, write_page
from site_layout import standard_hero

data = json.loads((ROOT / 'assets/about-content.json').read_text())
visual = '<img src="../assets/factory-glass-production-hd.webp" width="1448" height="1086" alt="Производство стекла компании «Приоргласс»" loading="eager" fetchpriority="high"/><a class="standard-video-link" data-video="' + data['videoId'] + '" href="https://www.youtube.com/embed/' + data['videoId'] + '">' + data['videoLabel'] + '</a>'
hero = standard_hero('О нас', data['introHtml'], visual, eyebrow='О компании')
questions = deepcopy(PARTITIONS.select_one('#questions'))
questions.select_one('.partition-questions-copy p').string = 'Расскажите о вашем проекте. Ответим на вопросы о компании, производстве стекла, доставке и монтаже.'
questions.select_one('textarea')['placeholder'] = 'Ваш вопрос о компании, производстве или проекте'
questions.form['data-subject'] = 'Вопрос о компании «Приоргласс»'
main = hero + '<section class="container about-content">' + data['bodyHtml'] + '</section>' + str(local(HOME.select_one('#benefits'))) + str(local(HOME.select_one('.clients-section'))) + str(questions)
write_page('o-nas', 'about', 'О компании «Приоргласс» — производство и монтаж стеклянных конструкций', 'О компании «Приоргласс»: собственное производство стекла, опыт с 2002 года, выполненные проекты и контроль качества.', main, extra_styles=('about-content.css',))
print('Built About: all company content, 8 sectors, history, production and quality; shared hero, benefits, 33 client logos, questions and footer.')
