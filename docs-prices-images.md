# Изображения и контент страниц с ценами

Подготовлено 11 декабря 2026 года. Четыре новые тематические иллюстрации созданы встроенным инструментом `imagegen` по навыку `imagegen/SKILL.md`, без CLI. Это иллюстрации каталога, не фотографии выполненных объектов. Каждая сохранена в полном разрешении 1536 × 1024, без увеличения и обрезки; выполнено только кодирование WebP с качеством 95.

Остальные маленькие исходные изображения заменены соответствующими тематическими фотографиями из импортированного портфолио и материалами высокого разрешения, ранее подготовленными для сайта. Ширина используемых изображений — от 1024 до 2240 px. Источники и размеры отражены в `assets/prices-content.json`.

Оригиналы страниц:

- https://priorglass.ru/o-nas/prays-list/
- https://priorglass.ru/stoimost-izdelij-bez-montazha/
- https://priorglass.ru/stoimost-izdelij-s-montazhom/

Все пять исходных таблиц, 30 строк цен, девять фасадных решений, двенадцать других изделий, девять условий и шесть преимуществ сохранены. Историческая дата и цифры из оригинального текста не пересчитывались. Исходный заголовок «Фасадное остекление зданий» сохранён внутри страницы стоимости с монтажом; главный заголовок соответствует её назначению. Тексты и цены находятся в `assets/prices-content.json`. Блоки с условиями раскрываются по клику.

Сборка: `python scripts/generate-prices.py` (нужен BeautifulSoup). Используются общие компоненты `product_components.py` и `site_layout.py`, включая поддержку вложенного URL прайс-листа. Генератор обновляет ссылки на все три страницы во всех локальных HTML.

## Новые иллюстрации и полные промпты

### assets/prices/stemalite-hd.webp

1536 × 1024 px; 146808 bytes.

```text
Use case: product-mockup. Asset type: highest resolution landscape 3:2 premium architectural glass price catalogue photograph. Create a sharply detailed close three-quarter view of several thin opaque enamelled architectural glass sample panels (stemalite), deep graphite grey, muted teal, warm ivory, with glossy ceramic enamel on one side and clean polished glass edges. Panels overlap elegantly on a continuous pale blue-grey studio surface. Soft daylight, physically plausible thin flat glass, restrained reflections. Full bleed photograph, no white bands or borders, no text, logos, branding, watermark, collage or technical diagram.
```

### assets/prices/curved-glass-hd.webp

1536 × 1024 px; 220646 bytes.

```text
Use case: product-mockup. Asset type: highest resolution landscape 3:2 premium architectural glass price catalogue photograph. A realistic studio product photograph of two large transparent gently curved heat-bent architectural glass panels standing upright in stable discreet supports on a continuous pale blue-grey studio floor. Smooth constant-radius curvature, polished green-tinted thin edges, believable transparency and controlled reflections, softly blurred modern glass workshop behind. Emphasize actual curved glass with no cracks, no furniture, no distortion. Extremely crisp material detail, soft professional lighting. Full bleed, no white margins, no text, logos, watermark or diagram.
```

### assets/prices/spider-glazing-hd.webp

1536 × 1024 px; 622416 bytes.

```text
Use case: photorealistic-natural. Asset type: highest resolution landscape 3:2 architectural glass catalogue photograph, spider glazing. A professional architectural photograph from inside a refined contemporary public entrance atrium, showing a tall entirely clear glass facade held by precisely engineered stainless steel four-arm spider fittings at the panel corners on slender steel uprights. Emphasize the realistic spider connectors in the foreground and smooth glass panel geometry; transparent courtyard beyond. Natural bright daylight, straight architectural verticals, crisp details and believable hardware. No people, text, brands, logos, watermarks or white borders. Full bleed single photograph.
```

### assets/prices/cable-glazing-hd.webp

1536 × 1024 px; 453782 bytes.

```text
Use case: photorealistic-natural. Asset type: highest resolution landscape 3:2 architectural glass catalogue photograph, cable-net planar glazing. A professional architecture photograph from within a spacious contemporary building atrium, looking diagonally at an extremely tall transparent glass wall supported by a fine tensioned vertical and horizontal stainless steel cable net with small circular point fixings. Real rectangular glass panels, no bulky window mullions, taut cable grid, precise plausible glass fixings. Bright diffused daylight, blue sky and subtle urban reflections, clean contemporary architecture, straight perspective and sharp details. No people, text, logos, watermark, collage or white borders. Full bleed single photograph.
```

