# Страницы компании и обновлённые изображения

Подготовлено 11 декабря 2026 года. Импортированы шесть страниц: доставка, партнёрам, производство, сертификаты, отзывы и вакансии. Все исходные тексты, таблица цен, 10 разделов производства, 12 документов, 16 отзывов, пять вакансий и PDF оценки условий труда сохранены. Навигация, первый экран, хлебные крошки, заголовки, формы, футер и блок «Почему мы» используют общие компоненты сайта.

Сборка: `python scripts/generate-company.py` (нужен BeautifulSoup). Данные — `assets/company-content.json`. Общие ссылки на эти страницы, включая футер, нормализуются через `scripts/site_links.py`, который также вызывается общим сборщиком страницы.

## Изображения

Шесть изображений созданы встроенным инструментом imagegen по навыку `imagegen/SKILL.md`, без CLI: пять переработаны по оригинальным фотографиям, одно новое тематическое изображение партнёров. Это визуальные реконструкции и иллюстрации для сайта. Сохранены в полном разрешении 1536 × 1024 px, без увеличения и обрезки, кодирование WebP с качеством 98. Остальное оборудование использует ранее подготовленные изображения высокого разрешения. Исходные файлы доступны в `assets/company/`, происхождение и размеры перечислены в JSON.

Для сертификатов использованы полноразмерные файлы оригинальной страницы, вместо превью 211–293 px. Содержание документов, подписи, печати и водяные знаки не перерисовывались. Для отзывов использован полный набор 16 очищенных сканов главной, соответствующий исходной странице. Даты и условия из исходных документов/текстов не обновлялись.

### assets/company/glass-delivery-hd.webp

1536 × 1024 px; 481442 bytes.

Оригинал: https://priorglass.ru/wp-content/uploads/Dostavka-stekla-s-piramidoj.jpg

```text
Use case: precise-object-edit. Asset type: highest native resolution landscape 3:2 professional glass delivery company website photograph. Enhance and reconstruct this same white cab-over glass delivery truck with its tall dark metal A-frame rack for glass sheets behind the cab. Preserve the truck silhouette, cab shape, wheels, real rack geometry, industrial glass delivery function and three-quarter front viewpoint. Improve sharp detail, clean white paint, natural reflections and balanced bright daylight. Replace the distracting crowded parking background with a quiet modern industrial loading yard. The complete cab and A-frame rack must stay visible with breathing room for responsive crops. Keep vehicle surfaces clean and neutral, no added lettering, no fabricated company names or plate characters, no people, no white bands or borders. Professional photorealistic industrial photography, not a toy or diagram.
```

### assets/company/partners-hd.webp

1536 × 1024 px; 411402 bytes.

```text
Use case: photorealistic-natural. Asset type: highest native resolution landscape 3:2 premium architectural glass company website photograph, cooperation with architects and designers. Three adult architecture and interior design professionals, two women and one man aged 30 to 50, smile naturally after a productive project discussion at a contemporary bright studio. On the meeting table: neat architectural drawings and several real flat glass sample panels with subtle green polished edges. A completed transparent glass office partition is visible behind them. Authentic relaxed expressions and believable hands, understated smart casual clothing, soft daylight, editorial architecture business photography. Full bleed, no text, branding, watermark, collage or white borders. Avoid exaggerated stock-photo thumbs-up gestures.
```

### assets/company/chemical-tempering-hd.webp

1536 × 1024 px; 523348 bytes.

Оригинал: https://priorglass.ru/wp-content/uploads/2026/03/pechka-himicheskoj-zakalki.png

```text
Use case: precise-object-edit. Asset type: highest native resolution landscape 3:2 industrial photograph for a premium architectural glass company website. Edit the attached source image. Restore the same equipment identity, major geometry, real physical parts, original colors and proportions. Improve crisp straight edges, realistic materials, balanced daylight and small details; remove blur and compression artifacts. Present the complete machine in a tidy bright industrial hall with a neutral concrete floor, giving it a little breathing room for responsive crops. Do not invent a different model or new technical features. Full bleed photographic composition, no white canvas bands, border, watermark, people or overlaid text. Keep existing technical lettering understated rather than inventing new writing. Subject: faithfully restore the same blue chemical glass toughening equipment consisting of two rectangular blue chambers on black metal supports with a low central blue working bath/table between them and small grey control boxes. Keep the two-chamber arrangement and recognizable shapes.
```

### assets/company/enamel-roller-hd.webp

1536 × 1024 px; 552894 bytes.

Оригинал: https://priorglass.ru/wp-content/uploads/2026/03/pokraska-stekla-stemalit-1.jpg

```text
Use case: precise-object-edit. Asset type: highest native resolution landscape 3:2 industrial photograph for a premium architectural glass company website. Edit the attached source image. Restore the same equipment identity, major geometry, real physical parts, original colors and proportions. Improve crisp straight edges, realistic materials, balanced daylight and small details; remove blur and compression artifacts. Present the complete machine in a tidy bright industrial hall with a neutral concrete floor, giving it a little breathing room for responsive crops. Do not invent a different model or new technical features. Full bleed photographic composition, no white canvas bands, border, watermark, people or overlaid text. Keep existing technical lettering understated rather than inventing new writing. Subject: faithfully restore the same long blue and grey glass enamel roller coating line: rows of small blue guide wheels on a white conveyor, large coating rollers near the front, cream control cabinet and blue enclosed tunnel behind. Keep its continuous production-line arrangement.
```

### assets/company/bevel-machine-hd.webp

1536 × 1024 px; 520600 bytes.

Оригинал: https://priorglass.ru/wp-content/uploads/BAVELLONI-B75-e1454254038991.jpg

```text
Use case: precise-object-edit. Asset type: highest native resolution landscape 3:2 industrial photograph for a premium architectural glass company website. Edit the attached source image. Restore the same equipment identity, major geometry, real physical parts, original colors and proportions. Improve crisp straight edges, realistic materials, balanced daylight and small details; remove blur and compression artifacts. Present the complete machine in a tidy bright industrial hall with a neutral concrete floor, giving it a little breathing room for responsive crops. Do not invent a different model or new technical features. Full bleed photographic composition, no white canvas bands, border, watermark, people or overlaid text. Keep existing technical lettering understated rather than inventing new writing. Subject: faithfully restore the same long horizontal glass beveling machine with pale grey bed, dark grey central head, visible lower grinding wheels and tall rectangular glass support rail frame. Keep the whole long machine in frame and the glass-support uprights straight.
```

### assets/company/sandblasting-machine-hd.webp

1536 × 1024 px; 500210 bytes.

Оригинал: https://priorglass.ru/wp-content/uploads/Peskostruy-Magnetomat-e1454254168447.jpg

```text
Use case: precise-object-edit. Asset type: highest native resolution landscape 3:2 industrial photograph for a premium architectural glass company website. Edit the attached source image. Restore the same equipment identity, major geometry, real physical parts, original colors and proportions. Improve crisp straight edges, realistic materials, balanced daylight and small details; remove blur and compression artifacts. Present the complete machine in a tidy bright industrial hall with a neutral concrete floor, giving it a little breathing room for responsive crops. Do not invent a different model or new technical features. Full bleed photographic composition, no white canvas bands, border, watermark, people or overlaid text. Keep existing technical lettering understated rather than inventing new writing. Subject: faithfully restore the same blue and grey vertical glass sandblasting machine: large black vertical glass support panel on the left, tall narrow grey blast chamber near the right, slender control cabinet on the far right and a blue conveyor base. Keep this recognizable arrangement and original equipment geometry.
```


## Меню прайс-листа

Пункт «Фасадное остекление зданий» в обоих вариантах меню перенаправлен на локальную страницу `stoimost-izdelij-s-montazhom/index.html` и переименован в «Стоимость изделий с монтажом». Правило закреплено в общем нормализаторе ссылок и применяется ко всем HTML, включая вложенные страницы.
