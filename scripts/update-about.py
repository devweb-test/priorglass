#!/usr/bin/env python3
"""Add the canonical questions form and below-hero company presentation."""
from copy import deepcopy
from pathlib import Path
import hashlib
import re
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
path = ROOT / 'o-nas/index.html'
text = path.read_text()
soup = BeautifulSoup(text, 'html.parser')
questions = deepcopy(BeautifulSoup((ROOT / 'steklyannye-peregorodki/index.html').read_text(), 'html.parser').select_one('#questions'))
questions.select_one('.partition-questions-copy p').string = 'Расскажите о вашем проекте. Ответим на вопросы о компании, производстве стекла, доставке и монтаже.'
questions.select_one('textarea')['placeholder'] = 'Ваш вопрос о компании, производстве или проекте'
if not soup.select_one('#questions'):
    # Keep the original source content/hero untouched. Hidden legacy dialogs stay intact.
    anchor = '<dialog aria-label="Заказать звонок"'
    assert anchor in text
    text = text.replace(anchor, str(questions) + '\n' + anchor, 1)
else:
    previous = soup.select_one('#questions')
    lines = text.splitlines(keepends=True)
    start = sum(map(len, lines[:previous.sourceline - 1])) + previous.sourcepos
    end = text.index('</section>', start) + len('</section>')
    text = text[:start] + str(questions) + text[end:]
for name in ['about-content.css', 'shared-interior-blocks.css']:
    version = hashlib.sha256((ROOT / 'assets' / name).read_bytes()).hexdigest()[:12]
    if 'assets/' + name not in text:
        text = text.replace('</head>', '<link rel="stylesheet" href="../assets/' + name + '?v=' + version + '"/></head>', 1)
    else:
        text = re.sub(r'(assets/' + re.escape(name) + r')(?:\?v=[a-f0-9]+)?', lambda m: m[1] + '?v=' + version, text)
name = 'about-content.js'
version = hashlib.sha256((ROOT / 'assets' / name).read_bytes()).hexdigest()[:12]
if 'assets/' + name not in text:
    text = text.replace('</body>', '<script defer src="../assets/' + name + '?v=' + version + '"></script></body>', 1)
else:
    text = re.sub(r'(assets/' + re.escape(name) + r')(?:\?v=[a-f0-9]+)?', lambda m: m[1] + '?v=' + version, text)
path.write_text(text)
print('About page: added canonical questions and below-hero presentation; original hero/content preserved.')
