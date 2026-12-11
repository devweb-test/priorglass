#!/usr/bin/env python3
"""Apply shared typography/hero styles and canonical breadcrumbs to local HTML."""
from site_layout import ROOT, sync_page_layout

if __name__ == '__main__':
    count = sum(sync_page_layout(path) for path in sorted(ROOT.rglob('*.html')))
    print('Shared layout/breadcrumbs updated on', count, 'pages.')
