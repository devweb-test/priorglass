#!/usr/bin/env python3
"""Build named, size-limited price-card previews without changing full-size media.

Requires Pillow with AVIF support. Run before generate-partitions.py when changing
the catalogue's fullSizePath references. The existing page is patched only at
the 26 price-card image tags, preserving its other content and shared layout.
"""
from concurrent.futures import ThreadPoolExecutor
from io import BytesIO
import json
from pathlib import Path
import re

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
MAX_BYTES = 50_000
WIDTH = 800
DESTINATION = ROOT / 'assets/partitions/previews'
LETTERS = dict(zip(
    'абвгдеёжзийклмнопрстуфхцчшщъыьэюя',
    ['a', 'b', 'v', 'g', 'd', 'e', 'e', 'zh', 'z', 'i', 'j', 'k', 'l',
     'm', 'n', 'o', 'p', 'r', 's', 't', 'u', 'f', 'kh', 'c', 'ch', 'sh',
     'shch', '', 'y', '', 'e', 'yu', 'ya'],
))


def slug(title):
    text = ''.join(LETTERS.get(char, char) for char in title.lower())
    return re.sub(r'[^a-z0-9]+', '-', text).strip('-')


def optimize(row):
    photo = row['photo']
    source = photo.get('fullSizePath', photo['path'])
    with Image.open(ROOT / source) as original:
        image = ImageOps.exif_transpose(original).convert('RGB')
        original_size = image.size
        width = min(WIDTH, image.width)
        height = round(image.height * width / image.width)
        image = image.resize((width, height), Image.Resampling.LANCZOS)
    low, high = 1, 95
    best = None
    # Find the highest encoder quality that meets the strict decimal 50 KB cap.
    while low <= high:
        quality = (low + high) // 2
        output = BytesIO()
        image.save(output, 'AVIF', quality=quality, speed=4,
                   subsampling='4:4:4', max_threads=2)
        encoded = output.getvalue()
        if len(encoded) <= MAX_BYTES:
            best = (quality, encoded)
            low = quality + 1
        else:
            high = quality - 1
    if best is None:
        raise ValueError('Cannot meet image budget: ' + row['title'])
    quality, encoded = best
    path = DESTINATION / (slug(row['title']) + '.avif')
    path.write_bytes(encoded)
    return {
        'title': row['title'], 'source': source,
        'path': str(path.relative_to(ROOT)), 'width': width, 'height': height,
        'bytes': len(encoded), 'sourceBytes': (ROOT / source).stat().st_size,
        'sourceWidth': original_size[0], 'sourceHeight': original_size[1],
        'quality': quality,
    }


def build():
    data_path = ROOT / 'assets/partitions-content.json'
    data = json.loads(data_path.read_text())
    rows = data['types']
    assert len(rows) == 26
    assert len({slug(row['title']) for row in rows}) == len(rows)
    DESTINATION.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(4) as pool:
        results = list(pool.map(optimize, rows))
    for row, result in zip(rows, results):
        row['photo'].update({key: result[key] for key in ['path', 'width', 'height', 'bytes']})
        row['photo']['fullSizePath'] = result['source']
        row['photo']['optimizedPreview'] = {
            'format': 'AVIF', 'maxBytes': MAX_BYTES,
            'quality': result['quality'], 'width': result['width'],
            'subsampling': '4:4:4', 'encoderSpeed': 4,
        }
        print(result['path'], result['bytes'], 'bytes; quality', result['quality'], flush=True)
    page_path = ROOT / 'steklyannye-peregorodki/index.html'
    page = page_path.read_text()
    index = 0

    def replace(match):
        nonlocal index
        result = results[index]
        index += 1
        image = match[2]
        for attribute, value in [('src', '../' + result['path']),
                                 ('width', str(result['width'])),
                                 ('height', str(result['height']))]:
            image = re.sub(r'\b' + attribute + r'="[^"]*"',
                           lambda _: attribute + '="' + value + '"', image)
        return match[1] + image

    updated = re.sub(r'(<a\b[^>]*class="partition-type-photo"[^>]*>\s*)(<img\b[^>]*>)',
                     replace, page)
    assert index == 26
    page_path.write_text(updated)
    data['typePreviewSource'] = 'Named AVIF price-card previews derived from the current full-size images.'
    data_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    report = {
        'page': 'steklyannye-peregorodki/index.html', 'maxBytesPerPreview': MAX_BYTES,
        'format': 'AVIF', 'previewWidth': WIDTH,
        'note': 'Resized, visually optimized lossy previews; full-size source files remain unchanged.',
        'totalBeforeBytes': sum(result['sourceBytes'] for result in results),
        'totalAfterBytes': sum(result['bytes'] for result in results),
        'images': results,
    }
    (ROOT / 'assets/partition-preview-optimization.json').write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print('Total:', report['totalBeforeBytes'], '->', report['totalAfterBytes'], 'bytes', flush=True)


if __name__ == '__main__':
    build()
