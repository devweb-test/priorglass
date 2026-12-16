# Перенос страниц перегородок на общий шаблон

Дата: 16 декабря 2026 года.

Подготовлены 18 дочерних страниц из меню и каталога раздела перегородок. Общая страница «Офисные перегородки», офисные подвиды (раздвижные для офиса, шумоизоляционные, с жалюзи, стационарные, алюминиевые, OPEN SPACE) и исходная страница с H1 «Цельностеклянные офисные перегородки» исключены. Их шаблоны и контент не переделаны; обновлены только общие ссылки на перенесённые страницы.

Образец: https://devweb-test.github.io/priorglass/steklyannye-peregorodki/bezramnye-steklyannye-peregorodki/index.html

## Исходный текст без редакторских изменений

С оригиналами сверены 199 абзацев, 188 пунктов списков, 62 H2 и 516 ячеек таблиц. Полные исходные текстовые блоки дополнительно сопоставлены в последовательности целиком, включая текст вне абзацев. При сравнении нормализованы только пробельные символы. Слова, формулировки, числа, списки, подписи и порядок предложений не изменены.

H1, Title, description, keywords и Open Graph каждой страницы взяты с её оригинала. Подзаголовки H3 сохранены дословно и оформлены через div.visual-h3 по правилам проекта. Исторические формы заменены общими формами сайта; добавлены общие блоки из утверждённого образца. В характеристиках использованы исходные значения. Подпись цены и вывод суммы оформлены как в утверждённом образце: «Цена за м. кв.» и сумма без повторяющейся строки единицы измерения.

## Общие компоненты

Использованы общие шапка, хлебные крошки, подвал, сертификаты, «Почему мы?», «Нас выбирают», «Как мы работаем» в режиме изготовления с монтажом, «Остались вопросы?» и «Обсудим ваш проект». H1 имеет размер образца и один основной цвет на всех разрешениях. Структура текстовых разделов, наличие и состав прайс-листов зависят от оригинала. У межкомнатных перегородок исходной таблицы сроков нет, поэтому новая таблица не добавлена.

В примерах работ показаны настоящие объекты из перенесённого портфолио. Для ограждений выбраны ограждения, для сантехнических перегородок — душевые конструкции, для сауны — объект «Сауны»; для прочих страниц — соответствующие работы с перегородками. Иллюстрации продуктов не выдаются за фотографии выполненных объектов.

## Ссылки и перенаправления

Все ссылки на новые страницы и их исходные адреса-синонимы обновлены в существующих HTML-копиях и данных каталога. Для будущих генераций сопоставления записаны в scripts/site_links.py. Отдельные копии для перенаправляемых адресов не создаются. Пункт «Перегородки из стекла» ведёт на существующий основной раздел.

Список готовых страниц с абсолютными ссылками: [docs-partition-pages.md](docs-partition-pages.md).

## Изображения и промпты

Для первых экранов использованы чёткие тематические изображения проекта и семь новых иллюстраций. Оригинальные фотографии внутри текстовых разделов сохранены в максимальном доступном разрешении со ссылок оригинала, без искусственного увеличения. Всего перенесено 28 исходных изображений; некоторые оригинальные ссылки содержат версии существенно крупнее отображаемых миниатюр.

Новые иллюстрации: встроенный imagegen, 1536 × 1024, WebP quality 97. Все файлы находятся в assets/partition-details/. Полная конфигурация галерей и реальные объекты — в assets/partition-details-visuals.json.

### residential

Файл: `assets/partition-details/residential-hd.webp`

Промпт: Use case: product-mockup. Asset type: website product illustration for a glass partition manufacturer. Professional photorealistic architectural interior photograph, landscape 3:2, native high detail, bright clean natural light, realistic glass reflections and physically plausible precise construction details. No people, no text, no writing, no logos or watermark, no diagrams or ratings. This is a product illustration, not documentation of a completed customer project. Subject: A refined bright modern apartment with a clear full-height glass interior partition separating a living room from a quiet bedroom. Slim neutral perimeter channels, nearly invisible glass-to-glass joints, clear hinged glass door with realistic small patch fittings and handle. Warm pale wood floors and neutral furniture, natural daylight, wide three-quarter view showing complete glass panels and floor-ceiling junctions.

### wardrobe

Файл: `assets/partition-details/wardrobe-hd.webp`

Промпт: Use case: product-mockup. Asset type: website product illustration for a glass partition manufacturer. Professional photorealistic architectural interior photograph, landscape 3:2, native high detail, bright clean natural light, realistic glass reflections and physically plausible precise construction details. No people, no text, no writing, no logos or watermark, no diagrams or ratings. This is a product illustration, not documentation of a completed customer project. Subject: A stylish contemporary walk-in wardrobe behind a floor-to-ceiling lightly smoke-tinted glass partition with slim dark metal frames and two sliding glass doors on believable ceiling track. Organized open wardrobe shelves and hanging clothing softly lit behind the glass, warm natural wood, clean bedroom foreground, precise hardware, clear credible transparent glass.

### sauna

Файл: `assets/partition-details/sauna-hd.webp`

Промпт: Use case: product-mockup. Asset type: website product illustration for a glass partition manufacturer. Professional photorealistic architectural interior photograph, landscape 3:2, native high detail, bright clean natural light, realistic glass reflections and physically plausible precise construction details. No people, no text, no writing, no logos or watermark, no diagrams or ratings. This is a product illustration, not documentation of a completed customer project. Subject: A modern private sauna entrance with a full-height clear heat-resistant glass partition and closed frameless hinged glass door. Cedar benches and timber walls behind transparent glass, warm integrated light, cool stone floor outside, natural wooden vertical door pull and credible stainless hinges, clean complete floor and ceiling connections. No people, steam, fog or fire.

### sanitary

Файл: `assets/partition-details/sanitary-hd.webp`

Промпт: Use case: product-mockup. Asset type: website product illustration for a glass partition manufacturer. Professional photorealistic architectural interior photograph, landscape 3:2, native high detail, bright clean natural light, realistic glass reflections and physically plausible precise construction details. No people, no text, no writing, no logos or watermark, no diagrams or ratings. This is a product illustration, not documentation of a completed customer project. Subject: A clean bright premium changing-room shower area divided by full-height satin-frosted glass sanitary partitions. Discreet stainless clamps and supports, simple hygienic stone tiles, correctly aligned shower cubicles with frosted glass hinged doors and stainless pulls, subtle daylight and realistic matte privacy glass. No people, branding or spa decorations.

### fire

Файл: `assets/partition-details/fire-hd.webp`

Промпт: Use case: product-mockup. Asset type: website product illustration for a glass partition manufacturer. Professional photorealistic architectural interior photograph, landscape 3:2, native high detail, bright clean natural light, realistic glass reflections and physically plausible precise construction details. No people, no text, no writing, no logos or watermark, no diagrams or ratings. This is a product illustration, not documentation of a completed customer project. Subject: A modern clean commercial corridor with a fully glazed framed fire-barrier partition and one closed glazed hinged door. Slim sturdy dark steel frame, plausible perimeter seals, a restrained overhead door closer and stainless lever handle, natural clear glass, pale stone walls and daylight. No fire, smoke, evacuation symbols, labels or fire-resistance numbers; the image illustrates the construction visually and is not certification evidence.

### retail

Файл: `assets/partition-details/retail-hd.webp`

Промпт: Use case: product-mockup. Asset type: website product illustration for a glass partition manufacturer. Professional photorealistic architectural interior photograph, landscape 3:2, native high detail, bright clean natural light, realistic glass reflections and physically plausible precise construction details. No people, no text, no writing, no logos or watermark, no diagrams or ratings. This is a product illustration, not documentation of a completed customer project. Subject: A modern shopping gallery with a tall clear all-glass shopfront partition and double glazed entry doors. Large transparent glass panes with minimal stainless patch fittings and neat floor channels, a softly lit understated fashion shop visible behind, bright natural atrium light, wide three-quarter angle. No signage, brand names, people, advertising or readable text.

### decorative

Файл: `assets/partition-details/decorative-hd.webp`

Промпт: Use case: product-mockup. Asset type: website product illustration for a glass partition manufacturer. Professional photorealistic architectural interior photograph, landscape 3:2, native high detail, bright clean natural light, realistic glass reflections and physically plausible precise construction details. No people, no text, no writing, no logos or watermark, no diagrams or ratings. This is a product illustration, not documentation of a completed customer project. Subject: A bright modern living and dining interior separated by a refined decorative glass partition. Full-height clear glass panes with an elegant restrained abstract botanical satin-frosted pattern and subtle pale teal tinted accents, thin neutral top and bottom channels and a matching glass door, realistic polished edges and glass transparency. The pattern is decorative, with no words, letters, logos or symbols.
