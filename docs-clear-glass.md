# Прозрачное стекло: перенос страницы и изображения

Первый экран обновлён по образцу типовых страниц «О нас», «Контакты» и «Наши объекты»: общий компонент `standard_hero`, светлый фон, текст и тематическое изображение в двух колонках, единые хлебные крошки и кнопки. На телефонах изображение расположено под текстом. Исходный вводный текст раскрывается по ссылке «Подробнее о материале»; сохранены параметры стекла и переход к ценам.

Источник: https://priorglass.ru/prozrachnoe-steklo/

Новая страница: https://devweb-test.github.io/priorglass/prozrachnoe-steklo/index.html

Оформление основано на страницах стеклопакетов и триплекса: общий первый экран, хлебные крошки, заголовки, таблица цен, контактные полосы, кнопки, модальные окна и форма. Шапка и футер копируются с главной. Блок «Почему мы?» — точная копия главной, «Остались вопросы?» — общая форма с темой прозрачного стекла.

## Контент

Сохранены вводный текст, заголовки «Использование прозрачного стекла» и «Прозрачное стекло оптом», три области применения, все абзацы об обработке и особенностях толщин. В таблице — все 10 толщин, исходные значения веса и все 22 строки цен. Для 15 и 19 мм, где в оригинале цена отсутствует, добавлено предложение уточнить её у менеджера без вымышленных сумм. Подробные тексты раскрываются по клику.

Ссылки на основную страницу прозрачного стекла заменены локальными на всех существующих страницах, включая вложенные объекты. Ссылки на ещё не перенесённые страницы отдельных толщин и оптовых поставок оставлены на оригинальном сайте. Исправлена исходная ошибочная ссылка «закалка стекла»: теперь она ведёт на локальное закалённое стекло.

## Изображения

Режим: встроенный `imagegen`, новая генерация. Оба изображения подготовлены в родном размере 1536 × 1024 без увеличения разрешения, обрезки и дорисовки средствами Python. Финальные файлы WebP, quality 97. Это иллюстрации материала: фотография образца в таблице общая для всех толщин; реальные толщина и вес указаны отдельно текстом. Она не используется для измерения толщины.

### hero

Файл: `assets/clear/clear-glass-hero-hd.webp` — 1536 × 1024 px.

Исходный результат инструмента: `/home/v_chernyshov/.codex/generated_images/01a1c08e-1df7-7811-b203-237cd91772ad/exec-073f15b5-a4b5-4dcd-bb52-5e2d8c99114f.png`.

Промпт:

```text
Use case: product-mockup. Asset type: wide hero photograph for a premium transparent float glass manufacturer website. Primary request: photorealistic high resolution product photography of three large perfectly transparent monolithic clear glass sheets standing upright with slight offsets on a clean pale icy blue studio surface, polished subtle natural green edges and realistic restrained reflections. One sheet slightly angled to reveal the edge; all sheets are flat ordinary clear glass, no lamination and no double glazing. Bright soft daylight, elegant architectural material photography, immaculate glass, generous framing so sheets stay fully visible. Palette pale blue, white, hints of teal; background softly graduated. Landscape 3:2, maximum native quality, crisply resolved glass edges. No words, letters, logos, watermark, people or equipment. This is a material illustration, not a representation of an actual factory.
```

### sample

Файл: `assets/clear/clear-glass-sample-hd.webp` — 1536 × 1024 px.

Исходный результат инструмента: `/home/v_chernyshov/.codex/generated_images/01a1c08e-1df7-7811-b203-237cd91772ad/exec-c5bff60c-dbf7-433f-a598-b28f876e2c35.png`.

Промпт:

```text
Use case: product-mockup. Asset type: catalog photograph of transparent monolithic float glass sample. Primary request: exceptionally sharp photorealistic close-up of a single rectangular clear flat glass sheet resting at a gentle diagonal on a pale icy blue matte surface, seen in three-quarter view. The whole sheet fits inside the composition with comfortable margin, perfectly straight polished edges, thin subtle green edge, clear colorless face through which the background is visible, physically plausible soft reflections and contact shadow. Premium material catalog photography, clean bright daylight, plain pale blue backdrop that matches #eefaff. Landscape 3:2, maximum native detail. A generic material sample with no implied thickness measurement. No text, numbers, thickness labels, logos, watermark, collage, frame, lamination or insulating air cavity.
```

## Воспроизведение

Данные оригинала: `assets/clear-content.json`. Метаданные изображений и промпты: `assets/clear-visuals.json`.

```bash
python scripts/generate-clear.py
```

Генератор использует общий `product_components.py` и нормализацию ссылок `site_links.py`. Стили страницы изолированы в `assets/clear.css`; оформление других страниц не менялось.

## Проверка

Все исходные абзацы, 10 толщин и значений веса, 22 строки цен сверены с оригиналом. На существующих 160 страницах изменения ограничены целевыми ссылками; внутренние пути проверены на всех глубинах вложенности. Проверены размеры 1680, 1440, 1024, 800, 768, 600, 390 и 320 px: горизонтального переполнения нет, все изображения загружаются. Проверены раскрытие текста, формы расчёта/письма, выбор изделия в заказе, увеличение образца, обязательные поля, белый цвет кнопок при наведении и переход из футера. Ошибок JavaScript нет. Генератор повторно создаёт побайтово идентичную страницу.
