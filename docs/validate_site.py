#!/usr/bin/env python3
"""Check the built site: internal links, images, language parity and leftovers. Run after build_site.py."""
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

OUT = Path(__file__).resolve().parent.parent / 'docs'
errors = []


class Scan(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs, self.ids = [], set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            self.ids.add(a['id'])
        for key in ('href', 'src'):
            if a.get(key):
                self.refs.append(a[key])


pages = {p: Scan() for p in OUT.rglob('*.html')}
for p, scan in pages.items():
    scan.feed(p.read_text())
for p, scan in pages.items():
    for ref in scan.refs:
        u = urlparse(ref)
        if u.scheme in ('http', 'https', 'mailto', 'data') or ref.startswith('#') and ref[1:] in scan.ids:
            continue
        if ref.startswith('#'):
            errors.append(f'{p.relative_to(OUT)}: missing anchor {ref}')
            continue
        path = unquote(u.path)
        target = (OUT / path.removeprefix('/DosiMate/')) if path.startswith('/DosiMate/') else (p.parent / path).resolve()
        if target.is_dir():
            target = target / 'index.html'
        if not target.exists():
            errors.append(f'{p.relative_to(OUT)}: broken link {ref}')
        elif u.fragment and target in pages and u.fragment not in pages[target].ids:
            errors.append(f'{p.relative_to(OUT)}: missing anchor {ref}')

sv = {p.relative_to(OUT / 'sv') for p in (OUT / 'sv').rglob('index.html')}
en = {p.relative_to(OUT / 'en') for p in (OUT / 'en').rglob('index.html')}
for missing in sv ^ en:
    errors.append(f'language pair missing: {missing}')
for p in OUT.rglob('*.html'):
    text = p.read_text()
    if 'Swedish interface' in text or 'Svenskt gränssnitt' in text:
        errors.append(f'{p.relative_to(OUT)}: outdated screenshot language note')
    if p.parent.name != 'docs' and '@' in text.replace('@media', '') and 'mailto' not in text:
        pass
print(f'{len(pages)} HTML pages checked; {len(errors)} problem(s).')
for line in errors:
    print(' -', line)
sys.exit(1 if errors else 0)
