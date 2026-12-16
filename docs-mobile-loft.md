# Мобильные, противопожарные, лофт и матовые перегородки

Для мобильных сохранены все пять сюжетов слайдера и выполнена их обработка; четыре изображения из блока «Почему мобильные офисные перегородки выгодно и удобно заказывать у нас?» обработаны и перемещены после текста блока «Преимущества мобильных перегородок». Исходные материалы и конфигурации экранов сохранены.

У противопожарных во вводном абзаце снята только ссылка с названия компании, исправлена закрывающая кавычка, удалены две указанные рекламные фразы с телефонами; из блока области применения удалено одно изображение. Остальной текст, заголовки, таблицы и SEO оставлены без изменений.

В слайдер лофта добавлены четыре обработанные фотографии исходной галереи; у матовых — одна обработанная фотография с оригинальной страницы.

- Мобильные — https://devweb-test.github.io/priorglass/steklyannye-peregorodki/mobilnye-peregorodki/index.html
- Противопожарные — https://devweb-test.github.io/priorglass/steklyannye-peregorodki/protivopozharnye-peregorodki-i-dveri/index.html
- Лофт — https://devweb-test.github.io/priorglass/steklyannye-peregorodki/steklyannye-peregorodki-loft/index.html
- Матовые — https://devweb-test.github.io/priorglass/steklyannye-peregorodki/matovye-steklyannye-peregorodki/index.html

Использован встроенный `image_gen`, режим редактирования. WebP сохранены в нативном разрешении результата без программного увеличения. У лофта удалён маленький угловой кредит на одном исходном изображении. Глобальные исходные файлы оставлены на месте для других страниц.

| Файл в репозитории | Размер | Исходник |
| --- | --- | --- |
| `assets/mobile-loft/loft-1-hd.webp` | 1448 × 1086 | https://priorglass.ru/wp-content/uploads/Steklyannye-peregorodki-loft.jpg |
| `assets/mobile-loft/loft-2-hd.webp` | 1448 × 1086 | https://priorglass.ru/wp-content/uploads/Steklyannye-peregorodki-loft1.jpg |
| `assets/mobile-loft/loft-3-hd.webp` | 1448 × 1086 | https://priorglass.ru/wp-content/uploads/Steklyannye-peregorodki-loft2.jpg |
| `assets/mobile-loft/loft-4-hd.webp` | 1536 × 1024 | https://priorglass.ru/wp-content/uploads/LOFT-20-800x533.jpg |
| `assets/mobile-loft/frosted-1-hd.webp` | 1402 × 1122 | https://priorglass.ru/wp-content/uploads/Karkasnye-peregorodki-1.jpg |
| `assets/mobile-loft/mobile-body-1-hd.webp` | 1536 × 1024 | https://priorglass.ru/wp-content/uploads/2015/06/Mobilnye-peregorodki-22-1024x682.jpg |
| `assets/mobile-loft/mobile-body-2-hd.webp` | 1448 × 1086 | https://priorglass.ru/wp-content/uploads/2015/06/Mobilnye-peregorodki-23.jpg |
| `assets/mobile-loft/mobile-body-3-hd.webp` | 1448 × 1086 | https://priorglass.ru/wp-content/uploads/2015/06/Mobilnye-peregorodki.jpg |
| `assets/mobile-loft/mobile-body-4-hd.webp` | 1448 × 1086 | https://priorglass.ru/wp-content/uploads/2015/06/Mobilnye-peregorodki-12.jpg |
| `assets/mobile-loft/mobile-gallery-1-hd.webp` | 1448 × 1086 | https://priorglass.ru/wp-content/uploads/2015/06/Mobilnye-peregorodki-24.jpg |
| `assets/mobile-loft/mobile-gallery-2-hd.webp` | 1448 × 1086 | https://priorglass.ru/wp-content/uploads/2015/06/Mobilnye-peregorodki-9.jpg |
| `assets/mobile-loft/mobile-gallery-3-hd.webp` | 1448 × 1086 | https://priorglass.ru/wp-content/uploads/2015/06/Mobilnye-peregorodki-11.jpg |
| `assets/mobile-loft/mobile-gallery-4-hd.webp` | 1448 × 1086 | https://priorglass.ru/wp-content/uploads/2015/06/Mobilnye-peregorodki-14.jpg |
| `assets/mobile-loft/mobile-gallery-main-hd.webp` | 1536 × 1024 | assets/office-partitions/mobile-hd.webp |

## Промпты обработки

### loft-1

```text
Use case: precise-object-edit. Asset type: high-resolution architectural product photograph for a glass partition website. Input is the edit target. Restore this exact photograph at maximum native output resolution and maximum photographic quality: remove compression artifacts, pixel stair-stepping, haze, noise and blur, enhance real edges, fittings and natural textures, balance exposure and color. Preserve original camera position, aspect ratio, exact room geometry, glass layout, pane count, profile grid, glass transparency, existing furniture, decorative patterns and all real construction details. No invented objects, no extra posts or panels, no text, captions, borders or watermark. Preserve the brick loft bedroom and study beyond black thin framed clear glass sliding partition, arched window, grey bedspread and pendant lamp.
```

### loft-2

```text
Use case: precise-object-edit. Asset type: high-resolution architectural product photograph for a glass partition website. Input is the edit target. Restore this exact photograph at maximum native output resolution and maximum photographic quality: remove compression artifacts, pixel stair-stepping, haze, noise and blur, enhance real edges, fittings and natural textures, balance exposure and color. Preserve original camera position, aspect ratio, exact room geometry, glass layout, pane count, profile grid, glass transparency, existing furniture, decorative patterns and all real construction details. No invented objects, no extra posts or panels, no text, captions, borders or watermark. Preserve the tall grey framed glass divider between sitting room at left and dining room at right, timber floor and original metal chandelier. Remove only the tiny CORNAS credit at the extreme bottom right, reconstructing the underlying floor/chair edge naturally.
```

### loft-3

```text
Use case: precise-object-edit. Asset type: high-resolution architectural product photograph for a glass partition website. Input is the edit target. Restore this exact photograph at maximum native output resolution and maximum photographic quality: remove compression artifacts, pixel stair-stepping, haze, noise and blur, enhance real edges, fittings and natural textures, balance exposure and color. Preserve original camera position, aspect ratio, exact room geometry, glass layout, pane count, profile grid, glass transparency, existing furniture, decorative patterns and all real construction details. No invented objects, no extra posts or panels, no text, captions, borders or watermark. Preserve the paired full-height dark grid-framed sliding glass leaves and open center, suspended top track, black ceiling beams, bar trolley and yellow chair.
```

### loft-4

```text
Use case: precise-object-edit. Asset type: high-resolution architectural product photograph for a glass partition website. Input is the edit target. Restore this exact photograph at maximum native output resolution and maximum photographic quality: remove compression artifacts, pixel stair-stepping, haze, noise and blur, enhance real edges, fittings and natural textures, balance exposure and color. Preserve original camera position, aspect ratio, exact room geometry, glass layout, pane count, profile grid, glass transparency, existing furniture, decorative patterns and all real construction details. No invented objects, no extra posts or panels, no text, captions, borders or watermark. Preserve the original dark grid-framed office glass partition and open hinged door, white chairs around red-leg table, TV on grey wall, corridor and ceiling lights.
```

### frosted-1

```text
Use case: precise-object-edit. Asset type: high-resolution architectural product photograph for a glass partition website. Input is the edit target. Restore this exact photograph at maximum native output resolution and maximum photographic quality: remove compression artifacts, pixel stair-stepping, haze, noise and blur, enhance real edges, fittings and natural textures, balance exposure and color. Preserve original camera position, aspect ratio, exact room geometry, glass layout, pane count, profile grid, glass transparency, existing furniture, decorative patterns and all real construction details. No invented objects, no extra posts or panels, no text, captions, borders or watermark. Preserve the corner framed office partition with fully frosted glass, horizontally striped frosted glass along corridor, pale timber door, greenish frame, tan carpet and suspended ceiling. Keep frosted privacy glass opaque/translucent, not clear.
```

### mobile-body-1

```text
Use case: precise-object-edit. Asset type: high-resolution architectural product photograph for a glass partition website. Input is the edit target. Restore this exact photograph at maximum native output resolution and maximum photographic quality: remove compression artifacts, pixel stair-stepping, haze, noise and blur, enhance real edges, fittings and natural textures, balance exposure and color. Preserve original camera position, aspect ratio, exact room geometry, glass layout, pane count, profile grid, glass transparency, existing furniture, decorative patterns and all real construction details. No invented objects, no extra posts or panels, no text, captions, borders or watermark. Preserve the office with facing rows of timber desks and drawers, mobile glass screens with integrated horizontal blinds, red brick wall sections and suspended ceiling. Do not remove blinds or change screen heights.
```

### mobile-body-2

```text
Use case: precise-object-edit. Asset type: high-resolution architectural product photograph for a glass partition website. Input is the edit target. Restore this exact photograph at maximum native output resolution and maximum photographic quality: remove compression artifacts, pixel stair-stepping, haze, noise and blur, enhance real edges, fittings and natural textures, balance exposure and color. Preserve original camera position, aspect ratio, exact room geometry, glass layout, pane count, profile grid, glass transparency, existing furniture, decorative patterns and all real construction details. No invented objects, no extra posts or panels, no text, captions, borders or watermark. Preserve low frosted glass office cubicles, tall clear glass wall behind, brown storage cabinet foreground and black office chairs. Do not turn low cubicles into full-height walls.
```

### mobile-body-3

```text
Use case: precise-object-edit. Asset type: high-resolution architectural product photograph for a glass partition website. Input is the edit target. Restore this exact photograph at maximum native output resolution and maximum photographic quality: remove compression artifacts, pixel stair-stepping, haze, noise and blur, enhance real edges, fittings and natural textures, balance exposure and color. Preserve original camera position, aspect ratio, exact room geometry, glass layout, pane count, profile grid, glass transparency, existing furniture, decorative patterns and all real construction details. No invented objects, no extra posts or panels, no text, captions, borders or watermark. Preserve the combined wood lower panels and horizontally frosted glass upper panels, aluminium frames, desks and blue chair. Do not replace timber sections or alter the panel configuration.
```

### mobile-body-4

```text
Use case: precise-object-edit. Asset type: high-resolution architectural product photograph for a glass partition website. Input is the edit target. Restore this exact photograph at maximum native output resolution and maximum photographic quality: remove compression artifacts, pixel stair-stepping, haze, noise and blur, enhance real edges, fittings and natural textures, balance exposure and color. Preserve original camera position, aspect ratio, exact room geometry, glass layout, pane count, profile grid, glass transparency, existing furniture, decorative patterns and all real construction details. No invented objects, no extra posts or panels, no text, captions, borders or watermark. Preserve the freestanding beige screens with grey metal frames and T-shaped feet, sunlit pale office and fixed glass partition at rear. Do not change the opaque beige panels into glass: the original mobile screen type must stay identical.
```

### mobile-gallery-1

```text
Use case: precise-object-edit. Asset type: high-resolution architectural product photograph for a glass partition website. Input is the edit target. Restore this exact photograph at maximum native output resolution and maximum photographic quality: remove compression artifacts, pixel stair-stepping, haze, noise and blur, enhance real edges, fittings and natural textures, balance exposure and color. Preserve original camera position, aspect ratio, exact room geometry, glass layout, pane count, profile grid, glass transparency, existing furniture, decorative patterns and all real construction details. No invented objects, no extra posts or panels, no text, captions, borders or watermark. Preserve original L-shaped timber office desks, mobile screens with clear glass and integrated horizontal blinds above timber lower sections, grey aluminium frames and chairs.
```

### mobile-gallery-2

```text
Use case: precise-object-edit. Asset type: high-resolution architectural product photograph for a glass partition website. Input is the edit target. Restore this exact photograph at maximum native output resolution and maximum photographic quality: remove compression artifacts, pixel stair-stepping, haze, noise and blur, enhance real edges, fittings and natural textures, balance exposure and color. Preserve original camera position, aspect ratio, exact room geometry, glass layout, pane count, profile grid, glass transparency, existing furniture, decorative patterns and all real construction details. No invented objects, no extra posts or panels, no text, captions, borders or watermark. Preserve the low combined partitions with clear glass upper, teal fabric center band and light timber lower panels, corner cubicle desk, grey carpet and city window. Keep all original materials and colors.
```

### mobile-gallery-3

```text
Use case: precise-object-edit. Asset type: high-resolution architectural product photograph for a glass partition website. Input is the edit target. Restore this exact photograph at maximum native output resolution and maximum photographic quality: remove compression artifacts, pixel stair-stepping, haze, noise and blur, enhance real edges, fittings and natural textures, balance exposure and color. Preserve original camera position, aspect ratio, exact room geometry, glass layout, pane count, profile grid, glass transparency, existing furniture, decorative patterns and all real construction details. No invented objects, no extra posts or panels, no text, captions, borders or watermark. Preserve low cubicles with pale mint frosted panels and horizontally striped glass tops, grey frames, black chairs, white desks and filing drawers. Preserve exact height and original frosted design.
```

### mobile-gallery-4

```text
Use case: precise-object-edit. Asset type: high-resolution architectural product photograph for a glass partition website. Input is the edit target. Restore this exact photograph at maximum native output resolution and maximum photographic quality: remove compression artifacts, pixel stair-stepping, haze, noise and blur, enhance real edges, fittings and natural textures, balance exposure and color. Preserve original camera position, aspect ratio, exact room geometry, glass layout, pane count, profile grid, glass transparency, existing furniture, decorative patterns and all real construction details. No invented objects, no extra posts or panels, no text, captions, borders or watermark. Preserve freestanding office screens with silver frames, integrated horizontal blinds in clear glass upper panels and solid grey lower panels, beige carpet, original desks and black chairs. Do not remove the lower solid panels.
```

### mobile-gallery-main

```text
Use case: precise-object-edit. Asset type: high-resolution architectural product photo for a mobile glass partition slider. Input is the edit target. Refine this existing photograph at maximum native output resolution with landscape 3:2 framing (1536 x 1024 or greater). Improve optical sharpness, glass-edge definition, detailed realistic metalwork and surface textures. Preserve the exact layout of full-height freestanding frosted glass privacy screens with slim silver frames and T-shaped feet on castor wheels, open airy white office, timber desks, original office chairs, plants and ceiling lights. Do not redesign any screens, add new panes, enlarge panels or change frosting. Keep original daylight, white/grey/wood palette and calm composition. No new objects, no text, no watermark, no frame.
```

