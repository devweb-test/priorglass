#!/usr/bin/env python3
"""Apply verified original H2 text without reserializing other page content."""
from source_headings import ROOT, sync_source_headings

if __name__ == '__main__':
    changed = 0
    for path in sorted(ROOT.rglob('*.html')):
        original = path.read_text()
        updated = sync_source_headings(original, path)
        if updated != original:
            path.write_text(updated)
            changed += 1
    print('Official source H2 wording and UI-label semantics updated on', changed, 'pages.')
