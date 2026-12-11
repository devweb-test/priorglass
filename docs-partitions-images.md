# Обработка фотографий перегородок

Метод: встроенный imagegen. Удалены фирменные надписи на четырёх изображениях каталога. Исходные фотографии сохранены рядом; итоговые изображения преобразованы в WebP без дополнительной ретуши.

| Карточка | Исходный файл | Итоговый файл | Размер |
| --- | --- | --- | --- |
| Цельностеклянные перегородки | [type-01.webp](assets/partitions/type-01.webp) | [type-01-clean.webp](assets/partitions/type-01-clean.webp) | 1402 × 1122 |
| Перегородки OPEN SPACE | [type-10.webp](assets/partitions/type-10.webp) | [type-10-clean.webp](assets/partitions/type-10-clean.webp) | 1445 × 1088 |
| Стеклянные ограждения | [type-12.webp](assets/partitions/type-12.webp) | [type-12-clean.webp](assets/partitions/type-12-clean.webp) | 1448 × 1086 |
| Каркасные перегородки | [type-20.webp](assets/partitions/type-20.webp) | [type-20-clean.webp](assets/partitions/type-20-clean.webp) | 1535 × 1024 |

## Финальные промпты

### type-01-clean.webp

Use case: precise-object-edit. Asset type: existing glass-partition catalog photograph. Edit target: the attached original image (800 by 640 pixels, 5:4). Primary request: remove ONLY the large translucent white rectangle and turquoise Cyrillic ПРИОРГЛАСС company logo in the lower right. Seamlessly reconstruct carpeted office flooring, glass partition edges and reflections beneath that added overlay. Preserve the exact existing room, glass partition geometry, furniture, camera angle, lighting, colors, reflections, natural photo texture, original framing and aspect ratio. Keep all real architectural details unchanged; do not redesign, restage, zoom, crop, blur, stylize or add elements. This is a faithful local cleanup of the branding overlay, not a new scene. No replacement letters, logo or watermark. Keep the complete original photograph composition.

### type-10-clean.webp

Use case: precise-object-edit. Asset type: existing glass-partition catalog photograph. Edit target: the attached original image (800 by 603 pixels). Primary request: remove ONLY the translucent white rectangle and turquoise Cyrillic ПРИОРГЛАСС company logo in the lower right. Seamlessly reconstruct beige carpet and the base of the office cubicle partition beneath that added overlay. Preserve the exact existing room, glass partition geometry, furniture, camera angle, lighting, colors, reflections, natural photo texture, original framing and aspect ratio. Keep all real architectural details unchanged; do not redesign, restage, zoom, crop, blur, stylize or add elements. This is a faithful local cleanup of the branding overlay, not a new scene. No replacement letters, logo or watermark. Keep the complete original photograph composition.

### type-12-clean.webp

Use case: precise-object-edit. Asset type: existing glass-partition catalog photograph. Edit target: the attached original image (800 by 600 pixels, 4:3). Primary request: remove ONLY the outlined black and turquoise Latin priorglass wordmark in the lower right. Seamlessly reconstruct plant pot, glass stair railing, floor and background details beneath that added overlay. Preserve the exact existing room, glass partition geometry, furniture, camera angle, lighting, colors, reflections, natural photo texture, original framing and aspect ratio. Keep all real architectural details unchanged; do not redesign, restage, zoom, crop, blur, stylize or add elements. This is a faithful local cleanup of the branding overlay, not a new scene. No replacement letters, logo or watermark. Keep the complete original photograph composition.

### type-20-clean.webp

Use case: precise-object-edit. Asset type: existing glass-partition catalog photograph. Edit target: the attached original image (800 by 534 pixels, approximately 3:2). Primary request: remove ONLY the translucent white rectangle and turquoise Cyrillic ПРИОРГЛАСС company logo in the lower right. Seamlessly reconstruct gray office carpet and the corridor floor beneath that added overlay. Preserve the exact existing room, glass partition geometry, furniture, camera angle, lighting, colors, reflections, natural photo texture, original framing and aspect ratio. Keep all real architectural details unchanged; do not redesign, restage, zoom, crop, blur, stylize or add elements. This is a faithful local cleanup of the branding overlay, not a new scene. No replacement letters, logo or watermark. Keep the complete original photograph composition.
