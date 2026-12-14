# Стекло по толщинам: страницы, контент и изображения

Перенесены десять страниц из таблицы прозрачного стекла. Первые экраны используют общий компонент типовых страниц, как у страницы прозрачного стекла. Шапка, футер, хлебные крошки, размеры заголовков, кнопки, модальные окна и форма вопросов — общие компоненты сайта. На каждой странице добавлены «Почему мы?» с главной, «Остались вопросы?» и контактная полоса «Обсудим ваш проект».

## Страницы

| Страница | Копия | Оригинал |
|---|---|---|
| Стекло 2 мм | https://devweb-test.github.io/priorglass/prozrachnoe-steklo/steklo-2-mm/index.html | https://priorglass.ru/prozrachnoe-steklo/steklo-2-mm/ |
| Стекло 3 мм | https://devweb-test.github.io/priorglass/prozrachnoe-steklo/steklo-3-mm/index.html | https://priorglass.ru/prozrachnoe-steklo/steklo-3-mm/ |
| Стекло 4 мм | https://devweb-test.github.io/priorglass/prozrachnoe-steklo/steklo-4mm/index.html | https://priorglass.ru/prozrachnoe-steklo/steklo-4mm/ |
| Стекло 5 мм | https://devweb-test.github.io/priorglass/prozrachnoe-steklo/steklo-5mm/index.html | https://priorglass.ru/prozrachnoe-steklo/steklo-5mm/ |
| Стекло 6 мм | https://devweb-test.github.io/priorglass/prozrachnoe-steklo/steklo-6mm/index.html | https://priorglass.ru/prozrachnoe-steklo/steklo-6mm/ |
| Стекло 8 мм | https://devweb-test.github.io/priorglass/prozrachnoe-steklo/steklo-8mm/index.html | https://priorglass.ru/prozrachnoe-steklo/steklo-8mm/ |
| Стекло 10 мм | https://devweb-test.github.io/priorglass/prozrachnoe-steklo/steklo-10mm/index.html | https://priorglass.ru/prozrachnoe-steklo/steklo-10mm/ |
| Стекло 12 мм | https://devweb-test.github.io/priorglass/prozrachnoe-steklo/steklo-12-mm/index.html | https://priorglass.ru/prozrachnoe-steklo/steklo-12-mm/ |
| Стекло 15 мм | https://devweb-test.github.io/priorglass/prozrachnoe-steklo/steklo-15-mm/index.html | https://priorglass.ru/prozrachnoe-steklo/steklo-15-mm/ |
| Стекло 19 мм | https://devweb-test.github.io/priorglass/prozrachnoe-steklo/steklo-19-mm/index.html | https://priorglass.ru/prozrachnoe-steklo/steklo-19-mm/ |

## Контент и ссылки

Сохранены все исходные H1 и H2, описания, списки, контакты в тексте и таблицы цен. Для страниц без таблиц новые цены не придумываются. Данные в первом экране о весе взяты из исходной таблицы прозрачного стекла. WordPress-формы заменены общими действующими элементами обратной связи копии сайта. Ссылки из ценовой таблицы и блока толщины на главной ведут на новые локальные страницы. Между толщинами можно переключаться прямо на странице, а хлебные крошки возвращают в общий каталог.

Title, description, keywords и Open Graph перенесены с соответствующих оригиналов в `assets/source-seo.json`; работают общие правила повторной генерации. H2 не сочиняются. Основной текст оформлен без тегов `strong`.

Данные: `assets/glass-thickness-content.json`. Генератор: `scripts/generate-glass-thickness.py`. Оформление: `assets/glass-thickness.css`. Метаданные фотографий: `assets/glass-thickness-visuals.json`.

## Изображения

Четыре новых фотографии созданы встроенным инструментом `imagegen`. Это тематические иллюстрации материала и его применения, без утверждения о конкретном выполненном объекте или точных размерах изображённого изделия. Они не используются как чертежи или данные испытаний. Фотографии стекла используются группами на соответствующих страницах; точные толщина и вес даны отдельно текстом. Все файлы сохраняют родное разрешение 1536 × 1024, формат WebP, quality 97, без увеличения разрешения и обрезки средствами Python.

### thin-glass

Финальный файл: `assets/glass-thickness/thin-glass-hd.webp` — 1536 × 1024 px.

Режим: встроенная генерация. Исходный финальный результат: `/home/v_chernyshov/.codex/generated_images/01a1c08e-1df7-7811-b203-237cd91772ad/exec-5c4e2329-33cc-4442-8d15-07f05a47dac0.png`.

Промпт генерации:

```text
Use case: product-mockup. Asset type: high quality hero photograph for thin clear flat glass product pages. Primary request: premium photorealistic material photography of four thin clear monolithic float glass rectangular sheets arranged in a precise gently fanned stack on a clean pale icy blue matte surface. Close three-quarter view with all sheet corners clearly in frame, very fine subtle natural green edges, completely transparent faces, physically realistic soft reflections. Bright diffused studio daylight, calm architectural catalog style, exceptionally crisp focus, no dirty glass, no flat white empty bands. Landscape 3:2, maximum native detail. This is a generic material illustration, with no implied thickness measurement. No words, numbers, rulers, dimensional arrows, logos, watermark, people, frames, lamination or double glazing.
```

### glass-edges

Финальный файл: `assets/glass-thickness/glass-edges-hd.webp` — 1536 × 1024 px.

Режим: встроенная генерация и встроенное редактирование физического расположения листов. Исходный финальный результат: `/home/v_chernyshov/.codex/generated_images/01a1c08e-1df7-7811-b203-237cd91772ad/exec-b4a01e4c-56eb-4aaa-a2a7-7c9e9e64ec70.png`.

Промпт генерации:

```text
Use case: product-mockup. Asset type: hero product photograph for clear monolithic float glass sheets. Primary request: premium photorealistic close-up of five clear rectangular flat glass plates, gently offset in a clean geometric stack, showing straight polished natural green edges and clear transparent broad faces. Glass sheets substantial but not huge blocks. Three-quarter architectural materials photography on a pale icy blue studio surface, soft directional daylight, immaculate clear glass, elegantly restrained reflections and soft shadows. All corners in frame with comfortable margins, landscape 3:2, maximum native detail. A generic product material illustration without any exact thickness scale. No text, numbers, logos, watermark, rulers, frame, foil, multi-layer lamination or double glazing.
```

Промпт финального редактирования (цель: `/home/v_chernyshov/.codex/generated_images/01a1c08e-1df7-7811-b203-237cd91772ad/exec-2458e434-54b7-48c0-bf70-89d4d833f280.png`):

```text
Edit this material product photograph. Keep the same five clear monolithic glass sheets, pale blue studio palette, camera angle, lighting and polished natural green edges. Correct only the physical arrangement: lower all sheets into a realistic compact stack resting on the surface, each sheet touching and supported by the sheet underneath it. Preserve a small lateral offset between sheets to reveal their edges. Remove every large air gap and all levitation; there must be no floating sheets. Keep glass transparent, straight and optically realistic. No text, numbers, scale, logos or watermark. Maximum native photographic detail.
```

### aquarium-glass

Финальный файл: `assets/glass-thickness/aquarium-glass-hd.webp` — 1536 × 1024 px.

Режим: встроенная генерация. Исходный финальный результат: `/home/v_chernyshov/.codex/generated_images/01a1c08e-1df7-7811-b203-237cd91772ad/exec-04ee812a-eb2b-454f-a7b7-7c3ceb22f20e.png`.

Промпт генерации:

```text
Use case: photorealistic-natural. Asset type: wide thematic image for aquarium glass product pages. Primary request: bright premium interior photograph of a large rectangular freshwater aquarium with impeccably transparent flat glass walls and clean visible polished greenish edges, a few natural small fish, aquatic plants and smooth rocks in crystal clear water. View from outside at three-quarter angle clearly shows the front pane and the side pane, refined light architectural interior softly out of focus, daylight and realistic soft aquarium lighting. Sophisticated blue-green palette, no dominant artificial cyan cast, exceptionally sharp optical detail, elegant calm atmosphere. Landscape 3:2, maximum native quality. Illustrative image, no claim of a particular constructed installation or glass engineering specification. No curved acrylic tunnel, sharks, text, brands, logos, people or watermarks.
```

### tempered-fragments

Финальный файл: `assets/glass-thickness/tempered-fragments-hd.webp` — 1536 × 1024 px.

Режим: встроенная генерация. Исходный финальный результат: `/home/v_chernyshov/.codex/generated_images/01a1c08e-1df7-7811-b203-237cd91772ad/exec-40c97281-f3b3-4894-80ab-52e63aec62a2.png`.

Промпт генерации:

```text
Use case: product-mockup. Asset type: high resolution illustrative photo of the safety fracture pattern of tempered glass. Primary request: physically plausible macro material photography of a fractured clear tempered glass sample lying safely on a pale icy blue surface. A cropped rectangular sample has a dense mosaic of small blunt roughly cubical fragments, still loosely arranged in the original pane, with a few small granules alongside it; show realistic greenish glass edges, soft refracted daylight and crisp microtexture. No long sharp dagger-like shards, no injury, no hands. Bright clean architectural material catalog presentation, landscape 3:2, maximum native detail. A generic illustration with no implied thickness or test certification. No written labels, numbers, logos or watermark.
```

### curved-glass

Финальный файл: `assets/prices/curved-glass-hd.webp` — 1536 × 1024 px.

Повторно использована существующая качественная тематическая иллюстрация проекта.

### clear-glass

Финальный файл: `assets/clear/clear-glass-hero-hd.webp` — 1536 × 1024 px.

Повторно использована существующая качественная тематическая иллюстрация проекта.

## Воспроизведение

```bash
python scripts/generate-glass-thickness.py
```

## Проверка

Все десять исходных H1 и наборы H2, 251 фрагмент текста/списков/таблиц и 58 ячеек цен сверены с оригиналами. Шапка, футер и «Почему мы?» совпадают с главной после учёта вложенности ссылок. Проверены 1440, 768, 390 и 320 px: все страницы без горизонтального переполнения, тематические фотографии загружаются в высоком разрешении. Проверены хлебные крошки, переходы из таблицы цен, переключение толщин, раскрытие вводного текста, формы расчёта и письма, обязательные поля, увеличение фото и белый цвет кнопок при наведении. В списках и карточках этапов нет наложения маркеров на текст; контактная полоса сохраняет общий стиль. Ошибок JavaScript нет. Повторная генерация даёт идентичный результат; ранее существовавшие страницы изменены только в ссылках на новые страницы.

## Единое оформление таблиц и открытый вводный текст

На страницах 8, 12, 15 и 19 мм полный текст из раскрывающегося блока первого экрана перенесён в открытую контентную область. В первом экране остаётся короткий вводный текст и переход к основной информации.

Все существующие таблицы приведены к двум колонкам: «Форма продажи материала» и «Цена за м.кв.». Подписи форм продажи унифицированы; особенности матового и закалённого стекла сохранены. Суммы не изменены, сокращение валюты — «руб.», единица площади указана в заголовке. Там, где исходник предлагает уточнить цену у менеджера, сохранено это сообщение.
