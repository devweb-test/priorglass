#!/usr/bin/env python3
"""Scope the canonical benefits/questions styles against older interior CSS.

Requires Playwright Chromium. Rebuild after changing shared homepage components.
"""
import asyncio
import functools
import http.server
import os
from pathlib import Path
import threading

from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[1]


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


async def build(port):
    async with async_playwright() as p:
        cached = sorted((Path.home() / '.cache/ms-playwright').glob('chromium-*/chrome-linux64/chrome'))
        executable = os.environ.get('CHROMIUM_EXECUTABLE') or (str(cached[-1]) if cached else None)
        browser = await p.chromium.launch(executable_path=executable, args=['--no-sandbox'])
        page = await browser.new_page(viewport={'width': 1440, 'height': 1000})
        await page.goto(f'http://127.0.0.1:{port}/steklyannye-peregorodki/index.html')
        css = await page.evaluate(r"""() => {
          const roots = [...document.querySelectorAll('#benefits,#questions')];
          const scope = 'body.interior-page #main :is(#benefits,#questions)';
          const split = selector => {
            const parts = []; let start = 0, depth = 0, quote = '';
            for (let i = 0; i < selector.length; i++) {
              const char = selector[i];
              if (quote) { if (char === '\\') i++; else if (char === quote) quote = ''; continue; }
              if (char === '"' || char === "'") quote = char;
              else if ('(['.includes(char)) depth++;
              else if (')]'.includes(char)) depth--;
              else if (char === ',' && !depth) { parts.push(selector.slice(start, i).trim()); start = i + 1; }
            }
            parts.push(selector.slice(start).trim()); return parts;
          };
          const relevant = selector => {
            const probe = selector.replace(/::[a-z-]+(?:\([^)]*\))?/g, '').replace(/:(hover|focus-visible|focus|active|disabled)(?![\w-])/g, '');
            try { return roots.some(root => root.matches(probe) || root.querySelector(probe)); }
            catch { return false; }
          };
          const collect = rules => [...rules].map(rule => {
            if (rule.type === CSSRule.STYLE_RULE) {
              const selectors = split(rule.selectorText).filter(relevant).map(s => s.replace(/\.partitions-page\b/g, '.interior-page'));
              if (!selectors.length) return '';
              return selectors.flatMap(s => [scope + ':is(' + s + ')', scope + ' :is(' + s + ')']).join(',') + '{' + rule.style.cssText + '}\n';
            }
            if (rule.type === CSSRule.MEDIA_RULE) {
              const content = collect(rule.cssRules);
              return content ? '@media ' + rule.conditionText + '{\n' + content + '}\n' : '';
            }
            return '';
          }).join('');
          const defaults = getComputedStyle(roots[0]);
          return '/* Generated from the canonical partition page. Run build-shared-interior-css.py after shared style changes. */\n'
            + scope + '{font-family:' + defaults.fontFamily + ';font-size:' + defaults.fontSize + ';line-height:' + (parseFloat(defaults.lineHeight) / parseFloat(defaults.fontSize)) + ';color:' + defaults.color + ';}\n'
            + scope + ' *{color:inherit;line-height:inherit;}\n'
            + scope + ' :is(input,textarea){line-height:inherit!important;}\n'
            + [...document.styleSheets].map(s => collect(s.cssRules)).join('');
        }""")
        await browser.close()
        (ROOT / 'assets/shared-interior-blocks.css').write_text(css)
        print(f'Generated {len(css)} bytes of shared benefits/questions styles.')


if __name__ == '__main__':
    server = http.server.ThreadingHTTPServer(
        ('127.0.0.1', 0), functools.partial(QuietHandler, directory=str(ROOT)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        asyncio.run(build(server.server_port))
    finally:
        server.shutdown()
        server.server_close()
