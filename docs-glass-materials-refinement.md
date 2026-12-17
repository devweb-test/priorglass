# Доработка трёх страниц стекла

Первые экраны согласованы по студийному стилю с прозрачным стеклом: светло-голубой фон, мягкий свет, зелёно-бирюзовые кромки, узнаваемые особенности каждого материала.

Подчёркивание телефона убрано только на этих трёх страницах. Характеристики первого экрана используют толщину из исходных прайсов (4 и 6 мм; 4–12 мм), для бронированного стекла — подбор толщины по классу защиты. Числовой максимальный формат на исходных страницах не указан, поэтому вместо заимствованного размера прозрачного стекла показано «По вашим размерам / формат изделий».

Галереи: армированное стекло — 3 изображения в ряду; безопасное — 5 и бронированное — 4 изображения в слайдерах, с тремя видимыми карточками на широком экране, стрелками, клавиатурным управлением, прокруткой касанием и увеличением. Все исходные тексты, заголовки, таблицы и SEO сохранены.

## Изображения и промпты

Встроенный image_gen: три редактирования по материалу и стилевому референсу, одна новая тематическая иллюстрация. Итоговые файлы WebP, quality=93, без изменения полученного разрешения. Исходные общие изображения других страниц не перезаписываются.

### assets/glass-materials/armirovannoe-steklo-obrazcy.webp

Режим: built-in image_gen edit with style reference. Размер: 1536 × 1024 px.

Референсы: `assets/glass-catalog/wired-glass-hd.webp`, `assets/clear/clear-glass-hero-hd.webp`.

```text
Use case: style-transfer. Asset type: landscape 3:2 hero product photograph for an architectural glass manufacturer. Input image 1 is the material edit target; input image 2 is the exact lighting, palette, composition and backdrop reference. Rework image 1 to match the airy premium studio style of image 2: pale icy blue background and reflective pale-blue surface, bright soft diffused daylight, subtle teal/green glass edges, generous framing, gentle shadows and restrained reflections. Show complete upright material sheets in a clean three-sheet offset composition, never an extreme cropped macro. Keep the specific material technically recognizable. No grey concrete plinth, no dark grey background, no text, numbers, logos or watermark. Maximum native resolution, ideally at least 1536px wide, photorealistic glass and straight accurate geometry. Material invariants: wire-reinforced glass with a fine, regular square steel-wire mesh embedded INSIDE slightly textured glass. All three upright sheets must clearly have embedded wire mesh. Keep the mesh evenly spaced, thin and physically plausible; it is not an external fence, decal or double glazing. Remove the old display stand and place sheets directly on the pale-blue studio surface as in reference image 2.
```

### assets/glass-materials/bezopasnoe-steklo-obrazcy.webp

Режим: built-in image_gen edit with style reference. Размер: 1536 × 1024 px.

Референсы: `assets/triplex/stratobel-hd.webp`, `assets/clear/clear-glass-hero-hd.webp`.

```text
Use case: style-transfer. Asset type: landscape 3:2 hero product photograph for an architectural glass manufacturer. Input image 1 is the material edit target; input image 2 is the exact lighting, palette, composition and backdrop reference. Rework image 1 to match the airy premium studio style of image 2: pale icy blue background and reflective pale-blue surface, bright soft diffused daylight, subtle teal/green glass edges, generous framing, gentle shadows and restrained reflections. Show complete upright material sheets in a clean three-sheet offset composition, never an extreme cropped macro. Keep the specific material technically recognizable. No grey concrete plinth, no dark grey background, no text, numbers, logos or watermark. Maximum native resolution, ideally at least 1536px wide, photorealistic glass and straight accurate geometry. Material invariants: clear laminated safety glass, two bonded glass plies with an almost invisible transparent interlayer, thin fine seam visible along the polished green edges of the sheets. Show three complete upright laminated glass sheets, one slightly angled to reveal bonded plies. Clear transparency through the faces, no cracked glass and no air cavity or spacer bars. The reference composition is monolithic glass but these edited material samples must remain subtly laminated.
```

### assets/glass-materials/bronirovannoe-steklo-obrazcy.webp

Режим: built-in image_gen edit with style reference. Размер: 1536 × 1024 px.

Референсы: `assets/triplex/sentryglas-hd.webp`, `assets/clear/clear-glass-hero-hd.webp`.

```text
Use case: style-transfer. Asset type: landscape 3:2 hero product photograph for an architectural glass manufacturer. Input image 1 is the material edit target; input image 2 is the exact lighting, palette, composition and backdrop reference. Rework image 1 to match the airy premium studio style of image 2: pale icy blue background and reflective pale-blue surface, bright soft diffused daylight, subtle teal/green glass edges, generous framing, gentle shadows and restrained reflections. Show complete upright material sheets in a clean three-sheet offset composition, never an extreme cropped macro. Keep the specific material technically recognizable. No grey concrete plinth, no dark grey background, no text, numbers, logos or watermark. Maximum native resolution, ideally at least 1536px wide, photorealistic glass and straight accurate geometry. Material invariants: thick transparent multi-ply laminated protective glass with multiple bonded glass plies and thin clear interlayer seams visible at the polished green/teal edges. Show three complete upright thick glass sheets, one angled so the multi-ply edge is obvious; distinguish from ordinary thin glass. Keep clear unbroken faces and airy pale-blue style. No bullet holes, projectiles, weapons, cracks, certification marks, air cavities or double-glazing spacers.
```

### assets/glass-materials/armirovannoe-steklo-primenenie.webp

Режим: built-in image_gen generation with style reference. Размер: 1448 × 1086 px.

Референсы: `assets/clear/clear-glass-hero-hd.webp`.

```text
Use case: photorealistic-natural. Asset type: high-quality landscape photograph for the gallery of wire-reinforced glass applications. Reference image is a palette and photographic lighting reference only. Create a realistic close architectural view of a large industrial interior window divided into three slim pale-grey steel frames, glazed with slightly textured translucent wire-reinforced glass with a very fine regular square steel mesh embedded inside every pane. Daylit clean modern workshop behind softly blurred glass, pale blue and cool white tones, faint machinery silhouettes, calm architectural atmosphere. Show the embedded mesh clearly in the foreground panes and realistic refraction, straight lines, premium architectural photography. The embedded wire spacing must be consistent and delicate, not an external fence. No people, text, brands, logos, diagrams, pictograms or watermarks. Maximum native resolution, at least 1536px wide if possible, landscape 4:3.
```
