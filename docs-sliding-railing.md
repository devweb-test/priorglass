# Обновление раздвижных перегородок и ограждений

Тексты, заголовки и SEO сохранены. На странице раздвижных перегородок первый абзац оставлен под H1, следующие два перенесены под галерею. У ограждений из раздела «Применение» удалено только изображение. На обеих страницах перегородок портфолио расширено до десяти реальных объектов со стеклянными перегородками.

- Раздвижные перегородки — https://devweb-test.github.io/priorglass/razdvizhnye-peregorodki-i-dveri/index.html
- Сдвижные перегородки — https://devweb-test.github.io/priorglass/steklyannye-peregorodki/sdvizhnye-peregorodki/index.html
- Стеклянные ограждения — https://devweb-test.github.io/priorglass/steklyannye-ograzhdeniya/index.html

Изображения переработаны встроенным инструментом `image_gen` в режиме редактирования исходных фотографий. Файлы WebP сохранены в исходном разрешении результата, без дополнительного программного увеличения. У изображения в производственном блоке удалена надпись; Зиларт кадрирован горизонтально вокруг ограждения.

| Файл в репозитории | Размер | Исходник |
| --- | --- | --- |
| `assets/sliding-railing/folding-room-hd.webp` | 1374 × 1145 | https://priorglass.ru/wp-content/uploads/Razdvizhnaya-sistema-Garmonika.jpg |
| `assets/sliding-railing/folding-office-hd.webp` | 1424 × 1104 | https://priorglass.ru/wp-content/uploads/Sistema-Garmonika-773x600.jpg |
| `assets/sliding-railing/folding-office-closed-hd.webp` | 1448 × 1086 | https://priorglass.ru/wp-content/uploads/razdvizhnye-peregorodki-i-dveri.png |
| `assets/sliding-railing/sliding-loft-hd.webp` | 1536 × 1024 | https://priorglass.ru/wp-content/uploads/Razdvizhnye-peregorodki-2-800x533.jpg |
| `assets/sliding-railing/shift-three-states-hd.webp` | 1448 × 1086 | https://priorglass.ru/wp-content/uploads/sdvizhnye-peregorodki.png |
| `assets/sliding-railing/shift-loft-hd.webp` | 1536 × 1024 | https://priorglass.ru/wp-content/uploads/Razdvizhnye-peregorodki-Transformer.jpg |
| `assets/sliding-railing/shift-red-folding-hd.webp` | 1448 × 1086 | https://priorglass.ru/wp-content/uploads/Razdvizhnye-peregorodki.jpg |
| `assets/sliding-railing/railing-freezone-hd.webp` | 1454 × 1082 | https://priorglass.ru/wp-content/uploads/2025/11/5307847234848682809.jpg |
| `assets/sliding-railing/railing-zilart-hd.webp` | 1536 × 1024 | https://priorglass.ru/wp-content/uploads/2025/10/tc-zilart-moll-2.jpg |
| `assets/sliding-railing/railing-bronze-hd.webp` | 1448 × 1086 | https://priorglass.ru/wp-content/uploads/ograditelnoe-steklo-bronza-dlya-lestnici.jpg |

## Промпты обработки

### folding-room

```text
Use case: precise-object-edit. The supplied original image is the edit target, not a loose style reference. Produce the highest available native-resolution photographic restoration. Preserve the actual architecture, glass panels, railings, doors, handles, fixings, materials, colours, furniture and camera viewpoint and their proportions. Reduce blur, noise and compression artifacts, recover natural straight edges and restrained texture, balance exposure without a stylized look. No redesign, invented structural details, extra people, new text, new logos or watermarks. Preserve original composition and aspect ratio unless an explicit landscape crop is requested below. Specific instructions: Restore the frosted folding glass panels in a private interior. Keep the same partly folded configuration, transparent narrow side strips, polished hinges, overhead rollers, vertical handle, stone-textured left edge, warm beige wall and light wood floor. Keep the side interior door at the right. No text or branding.
```

### folding-office

```text
Use case: precise-object-edit. The supplied original image is the edit target, not a loose style reference. Produce the highest available native-resolution photographic restoration. Preserve the actual architecture, glass panels, railings, doors, handles, fixings, materials, colours, furniture and camera viewpoint and their proportions. Reduce blur, noise and compression artifacts, recover natural straight edges and restrained texture, balance exposure without a stylized look. No redesign, invented structural details, extra people, new text, new logos or watermarks. Preserve original composition and aspect ratio unless an explicit landscape crop is requested below. Specific instructions: Restore this partly folded satin glass partition in the office/classroom. Preserve the exact panel configuration and hinges, silver overhead rail, the green-tinted folded panel on the right, blue upholstered seating at the left and blue writing chairs in the foreground. Preserve the actual ceiling and floor. No new text or branding.
```

### folding-office-closed

```text
Use case: precise-object-edit. The supplied original image is the edit target, not a loose style reference. Produce the highest available native-resolution photographic restoration. Preserve the actual architecture, glass panels, railings, doors, handles, fixings, materials, colours, furniture and camera viewpoint and their proportions. Reduce blur, noise and compression artifacts, recover natural straight edges and restrained texture, balance exposure without a stylized look. No redesign, invented structural details, extra people, new text, new logos or watermarks. Preserve original composition and aspect ratio unless an explicit landscape crop is requested below. Specific instructions: Restore the wide row of nearly closed satin-frosted folding glass panels. Preserve all original pane divisions, upper/lower polished hinges and rail, the blue writing chairs in the foreground, blue reception seating on the left and warm wall behind. Do not merge glass panels or invent more doors. No lettering or watermarks.
```

### sliding-loft

```text
Use case: precise-object-edit. The supplied original image is the edit target, not a loose style reference. Produce the highest available native-resolution photographic restoration. Preserve the actual architecture, glass panels, railings, doors, handles, fixings, materials, colours, furniture and camera viewpoint and their proportions. Reduce blur, noise and compression artifacts, recover natural straight edges and restrained texture, balance exposure without a stylized look. No redesign, invented structural details, extra people, new text, new logos or watermarks. Preserve original composition and aspect ratio unless an explicit landscape crop is requested below. Specific instructions: Remove the PRIORGLASS/ПРИОРГЛАСС wordmark and its translucent rectangular banner in the bottom-right corner completely. Reconstruct only the continuous plain floor that is covered by the overlay, without adding objects there. Restore the rest of the original photograph: tall frosted movable glass panels, the folded glass stack on the left, exposed white steel trusses and wooden roof with skylights, curved windows and tables/chairs behind. Preserve the exact panel positions and room geometry. Output clean high-detail photography with no letters or logo anywhere.
```

### shift-three-states

```text
Use case: precise-object-edit. The supplied original image is the edit target, not a loose style reference. Produce the highest available native-resolution photographic restoration. Preserve the actual architecture, glass panels, railings, doors, handles, fixings, materials, colours, furniture and camera viewpoint and their proportions. Reduce blur, noise and compression artifacts, recover natural straight edges and restrained texture, balance exposure without a stylized look. No redesign, invented structural details, extra people, new text, new logos or watermarks. Preserve original composition and aspect ratio unless an explicit landscape crop is requested below. Specific instructions: IMPORTANT: Preserve this THREE-PANEL photographic triptych as three separate side-by-side views of the same doorway, showing different open/folded/closed states. Do not merge the three photos into one room. Preserve the original three compositions, white frames, tall narrow dark glass panels, light wooden vertical posts, pale floor and stairway. Restore the crisp geometry and lighting. Do not add text, labels or state numbers.
```

### shift-loft

```text
Use case: precise-object-edit. The supplied original image is the edit target, not a loose style reference. Produce the highest available native-resolution photographic restoration. Preserve the actual architecture, glass panels, railings, doors, handles, fixings, materials, colours, furniture and camera viewpoint and their proportions. Reduce blur, noise and compression artifacts, recover natural straight edges and restrained texture, balance exposure without a stylized look. No redesign, invented structural details, extra people, new text, new logos or watermarks. Preserve original composition and aspect ratio unless an explicit landscape crop is requested below. Specific instructions: Restore the original industrial loft conference interior with movable frosted glass panels. Preserve the green-tinted folded stack at the far left, the exact positions of the partly open full-height panels, white exposed metal trusses, timber roof and skylights, arched windows and tables/chairs. Preserve all visible structural connections and floor. Do not add any lettering, logos or overlay.
```

### shift-red-folding

```text
Use case: precise-object-edit. The supplied original image is the edit target, not a loose style reference. Produce the highest available native-resolution photographic restoration. Preserve the actual architecture, glass panels, railings, doors, handles, fixings, materials, colours, furniture and camera viewpoint and their proportions. Reduce blur, noise and compression artifacts, recover natural straight edges and restrained texture, balance exposure without a stylized look. No redesign, invented structural details, extra people, new text, new logos or watermarks. Preserve original composition and aspect ratio unless an explicit landscape crop is requested below. Specific instructions: Restore the original classroom with the RED opaque acoustic partition folded into a compact stack on the right. Keep the same red end panel, white narrow stacked leaves, timber floor, black chairs/tables, ceiling, window wall, curtain and dark cabinet. Do NOT replace the red panels with clear glass. Keep all existing objects and proportions. No new people or lettering.
```

### railing-freezone

```text
Use case: precise-object-edit. The supplied original image is the edit target, not a loose style reference. Produce the highest available native-resolution photographic restoration. Preserve the actual architecture, glass panels, railings, doors, handles, fixings, materials, colours, furniture and camera viewpoint and their proportions. Reduce blur, noise and compression artifacts, recover natural straight edges and restrained texture, balance exposure without a stylized look. No redesign, invented structural details, extra people, new text, new logos or watermarks. Preserve original composition and aspect ratio unless an explicit landscape crop is requested below. Specific instructions: Actual Freezone project. Preserve the glass balustrade around the rectangular blue indoor surfing pool: exact clear-glass pane layout, thin joints and bottom mounting profile, pool shape, wooden deck and orange cushions in the foreground, steel roof trusses, lights and large windows. Do not invent extra metal posts or change the safety barrier geometry. Keep existing pool branding only where supported by the input (#indoorsurfing, @freezone.park); do not add new writing. Bright balanced natural photo, same original framing.
```

### railing-zilart

```text
Use case: precise-object-edit. The supplied original image is the edit target, not a loose style reference. Produce the highest available native-resolution photographic restoration. Preserve the actual architecture, glass panels, railings, doors, handles, fixings, materials, colours, furniture and camera viewpoint and their proportions. Reduce blur, noise and compression artifacts, recover natural straight edges and restrained texture, balance exposure without a stylized look. No redesign, invented structural details, extra people, new text, new logos or watermarks. Preserve original composition and aspect ratio unless an explicit landscape crop is requested below. Specific instructions: Actual Zilart Mall project. OUTPUT A LANDSCAPE 3:2 CROP suitable for a wide slider, focusing on the COMPLETE curved clear-glass railing around the large LED column, including its stainless handrail and all visible floor-mounted clamps. Crop away surplus empty floor below and excess upper screen, rather than inventing or extending the project. Preserve the original circle shape, glass joints, fastener positions, stainless column base and the berry/green content on the LED cylinder. Keep the existing escalator, mall surroundings and store signage only as in the original frame, no new lettering or shops. Restore clear glass reflections and crisp real material texture. No added architecture or invented railing segments.
```

### railing-bronze

```text
Use case: precise-object-edit. The supplied original image is the edit target, not a loose style reference. Produce the highest available native-resolution photographic restoration. Preserve the actual architecture, glass panels, railings, doors, handles, fixings, materials, colours, furniture and camera viewpoint and their proportions. Reduce blur, noise and compression artifacts, recover natural straight edges and restrained texture, balance exposure without a stylized look. No redesign, invented structural details, extra people, new text, new logos or watermarks. Preserve original composition and aspect ratio unless an explicit landscape crop is requested below. Specific instructions: Actual Bronze Staircase project. Preserve the exact bronze-tinted glass balustrade across the stair opening, dark continuous top handrail, pane seams, timber floor, beige walls, large rear windows with curtains and the hanging chandelier visible beyond the railing. Restore the natural bronze glass tint, improve dark exposure and bright-window balance, keep the same framing and construction without new balusters, decorations or rooms. No lettering or branding.
```

