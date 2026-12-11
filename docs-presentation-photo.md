# Обновление изображения стеклянной переговорной

11 декабря 2026 года. По скриншоту `img-2026-12-11-18-12-11.png` переработано изображение блока монтажа стеклянных конструкций на всех четырёх языковых страницах презентаций.

- Исходник: `assets/tempered/product-office-c3c4602caaf1.jpg`, 720 × 480 px.
- Новый файл: `assets/presentations/office-partitions-hd.webp`, 1536 × 1024 px, 1 502 070 bytes.
- Встроенный инструмент imagegen, режим редактирования по исходному изображению; CLI не использовался.
- Файл сохранён в полном разрешении результата, без увеличения и обрезки, в WebP без потерь. Площадь изображения увеличена примерно в 4,55 раза. Композиция стеклянной переговорной сохранена, детали интерьера реконструированы.
- Подключение закреплено в `scripts/generate-presentations.py`; HTML содержит фактические размеры нового изображения.

## Полный промпт

```text
Use case: precise-object-edit. Asset type: a premium architectural glass company website presentation photograph. Edit target: the attached original office photograph. Reconstruct and restore this same image at the highest supported native resolution, ideally 3072 x 2048 pixels, with genuinely crisp fine architectural detail, not merely a blurry enlarged file. Preserve the same viewpoint, scene layout and composition: a transparent floor-to-ceiling glass meeting room enclosure in a bright modern office, slim dark metal glass profiles, meeting table and grey office chairs behind the glass, pale stone tile corridor in the left foreground, large exterior windows overlooking a city on the right, soft natural sunlight. Keep the glass enclosure geometry and room arrangement faithful to the input. Improve definition of straight glass edges, clean reflections, chair fabric, metal fittings and tile seams. Photorealistic professional architecture photography, precise perspective, realistic transparency, balanced highlights, neutral cool daylight. Remove JPEG blockiness, blur and noise while keeping a natural photographic texture. Full bleed landscape 3:2 image. No text, logos, watermark, people, border, white margins, collage, new decorative objects or oversharpening halos.
```
