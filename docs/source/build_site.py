#!/usr/bin/env python3
"""Build the bilingual, dependency-free GitHub Pages site into docs/. Run from any directory."""
import json
import re
import shutil
import sys
from html import escape as e
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
from home_content import DEVICES, HELP_ARTICLE_SHOTS, HELP_ICONS, HELP_SHOTS, HOME, ICONS, SUPPORT, UI  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'Website'
OUT = ROOT / 'docs'
BASE = 'https://jonashedberg.github.io/DosiMate'
REPO = 'https://github.com/JonasHedberg/DosiMate'
LANGS = ('sv', 'en')
LASTMOD = '2026-12-10'
POL = json.loads((SRC / 'policies.json').read_text())
HELP = {l: json.loads((SRC / f'help-{l}.json').read_text()) for l in LANGS}
SKIP_SECTIONS = {'About the screenshots'}
IMG_W, IMG_H = 690, 1500


def fix_links(html):
    """Point directory links at index.html so the site also works when opened from disk (file://)."""
    def repl(m):
        path, frag = m.group(1), m.group(2) or ''
        if path.endswith('/') or path == '':
            if path == '' and frag:
                return m.group(0)
            path += 'index.html'
        return f'href="{path}{frag}"'
    return re.sub(r'href="((?![a-z][a-z0-9+.-]*:)[^"#?]*)(#[^"]*)?"', repl, html)


def icon(name, cls='icon'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{ICONS[name]}</svg>'


def rel(route, target):
    """Relative URL from a page route (e.g. 'sv/help/') to a site-root-relative target."""
    return '../' * len([x for x in route.split('/') if x]) + target


def phone(l, route, name, label, eager=False, extra=''):
    src = rel(route, f'assets/img/{l}-{name}.jpg')
    loading = '' if eager else ' loading="lazy"'
    alt = UI[l]['shot_alt'].format(label)
    return (f'<div class="phone{extra}"><img src="{src}" alt="{e(alt)}" width="{IMG_W}" height="{IMG_H}"'
            f'{loading} decoding="async"></div>')


WATCH_SHOTS = ('overview', 'dose', 'smartstack')


def watch(l, route, name, label):
    src = rel(route, f'assets/img/{l}-watch-{name}.jpg')
    alt = UI[l]['shot_alt'].format('Apple Watch – ' + label)
    return (f'<figure class="watch"><div class="watch-frame"><img src="{src}" alt="{e(alt)}" width="416" height="496" '
            f'loading="lazy" decoding="async"></div><figcaption>{e(label)}</figcaption></figure>')


def watch_row(l, route):
    d = DEVICES[l]
    return '<div class="watch-row">' + ''.join(watch(l, route, n, d['captions'][n]) for n in WATCH_SHOTS) + '</div>'


def figure(l, route, name, label):
    return f'<figure class="screenshot">{phone(l, route, name, label)}<figcaption>{e(label)}</figcaption></figure>'


def page(l, route, title, desc, body, active='', hero=None, og_title=None, jsonld=None):
    u = UI[l]
    other = 'en' if l == 'sv' else 'sv'
    counterpart = route.replace(l + '/', other + '/', 1)
    full_title = title if title.startswith('DosiMate') else f'{title} · DosiMate'
    links = [('features', l + '/#features', 'features'), ('help', l + '/help/', 'help'),
             ('support', l + '/support/', 'support'), ('privacy', l + '/privacy/', 'privacy')]
    nav = ''.join(f'<a href="{rel(route, href)}"{" aria-current=page" if active == key else ""}>{u[k]}</a>'
                  for k, href, key in links)
    canonical = BASE + '/' + route
    og = f'{BASE}/assets/og-{l}.png'
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ''
    if hero is None:
        hero = ''
    html = f'''<!doctype html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc, quote=True)}">
<meta name="theme-color" content="#07162b">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="{l}" href="{canonical}">
<link rel="alternate" hreflang="{other}" href="{BASE}/{counterpart}">
<link rel="alternate" hreflang="x-default" href="{BASE}/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="DosiMate">
<meta property="og:title" content="{e(og_title or full_title, quote=True)}">
<meta property="og:description" content="{e(desc, quote=True)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og}">
<meta property="og:locale" content="{'sv_SE' if l == 'sv' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{rel(route, 'assets/favicon.png')}">
<link rel="apple-touch-icon" href="{rel(route, 'assets/apple-touch-icon.png')}">
<script>document.documentElement.classList.add('js')</script>
<link rel="stylesheet" href="{rel(route, 'assets/site.css')}">
<script src="{rel(route, 'assets/site.js')}" defer></script>
{ld}
</head>
<body>
<a class="skip" href="#content">{u['skip']}</a>
<header class="site-header"><div class="wrap">
<a class="brand" href="{rel(route, l + '/')}"><img src="{rel(route, 'assets/app-icon.png')}" alt="" width="38" height="38">DosiMate</a>
<nav aria-label="{u['nav']}">{nav}<a class="lang" href="{rel(route, counterpart)}" lang="{other}" hreflang="{other}">{icon('globe')}{u['other']}</a></nav>
</div></header>
{hero}<main id="content">{body}</main>
{footer(l, route)}
</body>
</html>
'''
    dest = OUT / route / 'index.html'
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(fix_links(html))


def footer(l, route):
    u = UI[l]
    link = lambda href, text: f'<li><a href="{rel(route, href)}">{text}</a></li>'
    return f'''<footer class="site-footer"><div class="wrap">
<div class="cols">
<div><a class="brand" href="{rel(route, l + '/')}"><img src="{rel(route, 'assets/app-icon.png')}" alt="" width="38" height="38">DosiMate</a>
<p style="margin-top:14px;max-width:34ch">{e(HOME[l]['lead'])}</p></div>
<nav aria-label="{u['footer_nav']}"><h2>{u['footer_app']}</h2><ul>{link(l + '/#features', u['features'])}{link(l + '/help/', u['help'])}{link(l + '/support/', u['support'])}</ul></nav>
<nav aria-label="{u['footer_legal']}"><h2>{u['footer_legal']}</h2><ul>{link(l + '/privacy/', u['privacy'])}{link(l + '/choices/', u['choices'])}{link(l + '/terms/', u['terms'])}<li><a href="{REPO}">{u['github']}</a></li></ul></nav>
</div>
<p class="safety">{e(u['safety'])}</p>
<p>© 2026 Jonas Hedberg · {u['updated']}</p>
</div></footer>'''


def page_hero(l, eyebrow, title, intro, crumbs=''):
    return (f'<div class="page-hero"><div class="wrap">{crumbs}<p class="eyebrow">{e(eyebrow)}</p>'
            f'<h1>{e(title)}</h1><p class="lead">{e(intro)}</p></div></div>')


def store_badge(l):
    u = UI[l]
    apple = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12.152 6.896c-.948 0-2.415-1.078-3.96-1.04-2.04.027-3.91 1.183-4.961 3.014-2.117 3.675-.546 9.103 1.519 12.09 1.013 1.454 2.208 3.09 3.792 3.039 1.52-.065 2.09-.987 3.935-.987 1.831 0 2.35.987 3.96.948 1.637-.026 2.676-1.48 3.676-2.948 1.156-1.688 1.636-3.325 1.662-3.415-.039-.013-3.182-1.221-3.22-4.857-.026-3.04 2.48-4.494 2.597-4.559-1.429-2.09-3.623-2.324-4.39-2.376-2-.156-3.675 1.09-4.61 1.09zM15.53 3.83c.843-1.012 1.4-2.427 1.245-3.83-1.207.052-2.662.805-3.532 1.818-.78.896-1.454 2.338-1.273 3.714 1.338.104 2.715-.688 3.559-1.701"/></svg>')
    return (f'<span class="store-badge" role="img" aria-label="{e(u["store_small"])} {u["store_big"]}">{apple}'
            f'<span><small>{e(u["store_small"])}</small><strong>{u["store_big"]}</strong></span></span>')


def home(l):
    h = HOME[l]
    u = UI[l]
    route = l + '/'
    h1 = ''.join(f'<span>{e(x)}</span>' for x in re.split(r'(?<=\.)\s+', h['h1']))
    pills = ''.join(f'<span class="pill">{e(p)}</span>' for p in h['pills'])
    hero = f'''<section class="hero"><div class="wrap">
<div>
<p class="eyebrow" style="color:#7ff0c4">{e(h['eyebrow'])}</p>
<h1>{h1}</h1>
<p class="lead">{e(h['lead'])}</p>
<div class="actions">{store_badge(l)}<a class="button secondary" href="#features">{e(h['cta_features'])}</a></div>
<div class="pills">{pills}</div>
</div>
<div class="hero-art" aria-hidden="false"><span class="glow"></span>
{phone(l, route, 'reminders', 'reminders', extra=' back')}
{phone(l, route, 'today', 'today', eager=True, extra=' main')}
{phone(l, route, 'inventory', 'inventory', extra=' back-left')}
</div>
</div></section>'''
    trust = ''.join(f'<li>{icon(i)}<span>{e(t)}<small>{e(s)}</small></span></li>' for i, t, s in h['trust'])
    body = f'<div class="wrap trust reveal"><ul>{trust}</ul></div>'
    body += (f'<section class="block" id="features"><div class="wrap"><div class="section-head reveal"><p class="eyebrow">{e(h["features_eyebrow"])}</p>'
             f'<h2>{e(h["features_h2"])}</h2><p class="lead">{e(h["features_lead"])}</p></div>')
    for i, s in enumerate(h['showcase']):
        ticks = ''.join(f'<li>{icon("check")}<span>{e(b)}</span></li>' for b in s['bullets'])
        body += (f'<div class="showcase reveal{" flip" if i % 2 else ""}"><div class="shot">{phone(l, route, s["shot"], s["chip"])}</div>'
                 f'<div><span class="chip">{icon(s["icon"])}{e(s["chip"])}</span><h3 style="font-size:clamp(1.6rem,3vw,2.3rem)">{e(s["h"])}</h3>'
                 f'<p class="lead" style="font-size:1.1rem">{e(s["p"])}</p><ul class="ticks">{ticks}</ul></div></div>')
    body += '</div></section>'
    d = DEVICES[l]
    wb = ''.join(f'<li>{icon("check")}<span>{e(b)}</span></li>' for b in d['widget_bullets'])
    ab = ''.join(f'<li>{icon("check")}<span>{e(b)}</span></li>' for b in d['watch_bullets'])
    body += (f'<section class="block"><div class="wrap"><div class="section-head reveal"><span class="chip">{icon("watch")}{e(d["chip"])}</span>'
             f'<h2>{e(d["h"])}</h2><p class="lead">{e(d["p"])}</p></div>'
             f'<div class="devices reveal"><div class="device-card"><div class="shot">{phone(l, route, "widgets", d["widgets_alt"])}</div>'
             f'<h3>{e(d["widget_h"])}</h3><ul class="ticks">{wb}</ul></div>'
             f'<div class="device-card"><div class="shot">{watch_row(l, route)}</div><h3>{e(d["watch_h"])}</h3><ul class="ticks">{ab}</ul></div></div>'
             f'</div></section>')
    tiles = ''.join(f'<div class="tile reveal"><div class="ico">{icon(i)}</div><h3>{e(t)}</h3><p>{e(p)}</p></div>' for i, t, p in h['grid'])
    body += (f'<section class="block alt"><div class="wrap"><div class="section-head reveal"><h2>{e(h["grid_h2"])}</h2>'
             f'<p class="lead">{e(h["grid_lead"])}</p></div><div class="grid">{tiles}</div></div></section>')
    pts = ''.join(f'<li>{icon("shield")}<span><strong>{e(t)}</strong><br>{e(p)}</span></li>' for t, p in h['privacy_points'])
    body += (f'<section class="block"><div class="wrap"><div class="privacy-band reveal"><div><p class="eyebrow" style="color:#7ff0c4">{e(h["privacy_eyebrow"])}</p>'
             f'<h2>{e(h["privacy_h2"])}</h2><p class="lead">{e(h["privacy_lead"])}</p>'
             f'<p><a href="privacy/">{e(h["privacy_link"])} →</a></p></div><ul>{pts}</ul></div></div></section>')
    steps = ''.join(f'<li><h3>{e(t)}</h3><p>{e(p)}</p></li>' for t, p in h['steps'])
    body += (f'<section class="block alt"><div class="wrap"><div class="section-head reveal"><h2>{e(h["steps_h2"])}</h2></div>'
             f'<ol class="steps reveal">{steps}</ol></div></section>')
    faq = ''.join(f'<details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in h['faq'])
    body += (f'<section class="block"><div class="wrap"><div class="section-head reveal"><h2>{e(h["faq_h2"])}</h2></div>'
             f'<div class="faq-wrap reveal">{faq}</div></div></section>')
    body += (f'<section class="block" style="padding-top:0"><div class="wrap"><div class="cta reveal">'
             f'<img src="{rel(route, "assets/app-icon.png")}" alt="" width="96" height="96"><h2>{e(h["cta_h2"])}</h2><p>{e(h["cta_p"])}</p>'
             f'<div class="actions">{store_badge(l)}<a class="button light" href="help/">{e(h["cta_help"])}</a>'
             f'<a class="button secondary" href="{REPO}">{icon("github")}{u["github"]}</a></div>'
             f'<span class="soon">{e(h["cta_soon"])}</span></div></div></section>')
    jsonld = {'@context': 'https://schema.org', '@type': 'MobileApplication', 'name': 'DosiMate',
              'operatingSystem': 'iOS 26, watchOS 26', 'applicationCategory': 'HealthApplication',
              'description': h['description'], 'inLanguage': l, 'author': {'@type': 'Person', 'name': 'Jonas Hedberg'},
              'image': f'{BASE}/assets/app-icon.png'}
    page(l, route, h['title'], h['description'], body, hero=hero, jsonld=jsonld)


def help_pages(l):
    u = UI[l]
    articles = HELP[l]
    route = l + '/help/'
    cards = ''
    for a in articles:
        text = a['title'] + ' ' + a['subtitle'] + ' ' + ' '.join(s['title'] + ' ' + s['text'] for s in a['sections'] if s['title'] not in SKIP_SECTIONS)
        cards += (f'<a class="tile" data-search="{e(text, quote=True)}" href="{a["id"]}/"><div class="ico">{icon(HELP_ICONS[a["id"]])}</div>'
                  f'<h3>{e(a["title"])}</h3><p>{e(a["subtitle"])}</p></a>')
    body = (f'<div class="inner wrap" style="padding-block:clamp(36px,5vw,64px)"><div class="search">{icon("search")}<label class="skip" for="help-search">{u["search"]}</label>'
            f'<input id="help-search" type="search" placeholder="{u["search"]}…" autocomplete="off" aria-controls="help-results"></div>'
            f'<p id="no-results" role="status" hidden>{u["no_results"]}</p><div class="grid" id="help-results">{cards}</div></div>')
    crumbs = f'<p class="crumbs"><a href="../">{u["home_crumb"]}</a> / {u["help"]}</p>'
    page(l, route, u['help_title'], u['help_intro'], body,
         active='help', hero=page_hero(l, u['eyebrow_help'], u['help_title'], u['help_intro'], crumbs))
    for a in articles:
        aroute = f'{l}/help/{a["id"]}/'
        art_shot = HELP_ARTICLE_SHOTS.get(a['id']) or HELP_SHOTS.get(a.get('screenshot'))
        used = set()
        html = f'<div class="inner wrap" style="padding-block:clamp(36px,5vw,64px)"><div class="article-layout"><aside><h2>{u["toc"]}</h2><ol>'
        sections = [s for s in a['sections'] if s['title'] not in SKIP_SECTIONS]
        html += ''.join(f'<li><a href="#step-{i}">{e(s["title"])}</a></li>' for i, s in enumerate(sections))
        html += '</ol></aside><article>'
        if art_shot:
            used.add(art_shot)
            html += figure(l, aroute, art_shot, a['title'])
        for i, s in enumerate(sections):
            html += f'<section id="step-{i}"><h2>{e(s["title"])}</h2><p>{e(s["text"])}</p>'
            shot = HELP_SHOTS.get(s.get('screenshot'))
            if shot and shot not in used:
                used.add(shot)
                html += figure(l, aroute, shot, s['title'])
            html += '</section>'
        if a['id'] == 'watch':
            html += watch_row(l, aroute)
        html += f'<p><a href="../../support/">{u["get_support"]}</a> · <a href="../">{u["back_help"]}</a></p></article></div></div>'
        crumbs = f'<p class="crumbs"><a href="../../">{u["home_crumb"]}</a> / <a href="../">{u["help"]}</a> / {e(a["title"])}</p>'
        page(l, aroute, a['title'], a['subtitle'], html, active='help',
             hero=page_hero(l, u['eyebrow_help'], a['title'], a['subtitle'], crumbs))


def policy_pages(l):
    u = UI[l]
    for key, data in POL[l].items():
        route = f'{l}/{key}/'
        html = f'<div class="inner wrap" style="padding-block:clamp(36px,5vw,64px)"><p class="small" style="color:var(--muted)">{u["updated"]}</p><article class="prose">'
        html += ''.join(f'<section><h2>{e(t)}</h2><p>{e(p)}</p></section>' for t, p in data['sections'])
        html += f'<p><a href="../support/">{u["get_support"]}</a> · <a href="../choices/">{u["choices"]}</a></p>'
        if key == 'privacy':
            html += ('<p><a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub Privacy Statement</a> · '
                     '<a href="https://www.apple.com/legal/privacy/">Apple Privacy</a> · <a href="https://www.imy.se/">IMY</a></p>')
        if key == 'terms':
            html += '<p><a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Apple Standard EULA</a></p>'
        html += '</article></div>'
        page(l, route, data['title'], data['intro'], html, active='privacy' if key != 'terms' else '',
             hero=page_hero(l, u['eyebrow_legal'], data['title'], data['intro']))


def issue_url(title_prefix, body, label):
    return f'{REPO}/issues/new?title={quote(title_prefix)}&body={quote(body)}&labels={quote(label)}'


def support_page(l):
    s = SUPPORT[l]
    u = UI[l]
    route = l + '/support/'
    cards = ''
    for ic, t, p, btn, prefix, template, label in s['cards']:
        cards += (f'<div class="tile"><div class="ico">{icon(ic)}</div><h3>{e(t)}</h3><p>{e(p)}</p>'
                  f'<a class="button" href="{e(issue_url(prefix, template, label), quote=True)}">{e(btn)}</a></div>')
    html = f'<div class="inner wrap" style="padding-block:clamp(36px,5vw,64px)"><div class="support-grid">{cards}</div>'
    html += (f'<div class="notice"><h2>{e(s["public_h"])}</h2><p>{e(s["public_p"])}</p></div>'
             f'<div class="grid" style="grid-template-columns:repeat(2,1fr);margin-bottom:40px">'
             f'<a class="tile" href="../help/"><div class="ico">{icon("question")}</div><h3>{e(s["start_h"])}</h3><p>{e(s["start_p"])}</p></a>'
             f'<a class="tile" href="{REPO}/issues"><div class="ico">{icon("github")}</div><h3>{e(s["browse"])}</h3><p>github.com/JonasHedberg/DosiMate/issues</p></a></div>')
    how = ''.join(f'<li>{e(x)}</li>' for x in s['how'])
    html += (f'<article class="prose"><section><h2>{e(s["how_h"])}</h2><ol class="numbered">{how}</ol></section>'
             f'<section><h2>{e(s["check_h"])}</h2><p>{e(s["check_p"])}</p></section>'
             f'<section><h2>{e(s["med_h"])}</h2><p>{e(s["med_p"])}</p></section></article></div>')
    page(l, route, s['title'], s['intro'], html, active='support', hero=page_hero(l, u['eyebrow_support'], s['title'], s['intro']))


def root_pages():
    (OUT / 'index.html').write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>DosiMate · Svenska / English</title>
<meta name="description" content="DosiMate – läkemedelspåminnelser för iPhone och Apple Watch. Medication reminders for iPhone and Apple Watch.">
<meta name="theme-color" content="#07162b"><link rel="canonical" href="{BASE}/">
<link rel="alternate" hreflang="sv" href="{BASE}/sv/"><link rel="alternate" hreflang="en" href="{BASE}/en/"><link rel="alternate" hreflang="x-default" href="{BASE}/">
<meta property="og:title" content="DosiMate"><meta property="og:image" content="{BASE}/assets/og-en.png"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/favicon.png"><link rel="apple-touch-icon" href="assets/apple-touch-icon.png"><link rel="stylesheet" href="assets/site.css">
<script>try{{var p=(navigator.languages&&navigator.languages[0]||navigator.language||'en').toLowerCase();location.replace(p.indexOf('sv')===0?'sv/index.html':'en/index.html')}}catch(e){{}}</script></head>
<body><main class="language-home"><img src="assets/app-icon.png" alt="" width="112" height="112"><h1>DosiMate</h1>
<p>Läkemedelspåminnelser för iPhone och Apple Watch.<br>Medication reminders for iPhone and Apple Watch.</p>
<div class="actions"><a class="button light" lang="sv" href="sv/index.html">Svenska</a><a class="button secondary" lang="en" href="en/index.html">English</a></div></main></body></html>
''')
    (OUT / '404.html').write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>DosiMate · 404</title><link rel="stylesheet" href="/DosiMate/assets/site.css"></head>
<body><main class="language-home"><img src="/DosiMate/assets/app-icon.png" alt="" width="112" height="112"><h1>404</h1>
<p>Sidan finns inte. / Page not found.</p>
<div class="actions"><a class="button light" href="/DosiMate/sv/">Svenska</a><a class="button secondary" href="/DosiMate/en/">English</a></div></main></body></html>
''')


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / 'assets').mkdir(parents=True)
    (OUT / 'assets' / 'img').mkdir()
    for p in (SRC / 'img').iterdir():
        if p.suffix == '.jpg':
            shutil.copyfile(p, OUT / 'assets' / 'img' / p.name)
        else:
            shutil.copyfile(p, OUT / 'assets' / p.name)
    for name in ('site.css', 'site.js'):
        shutil.copyfile(SRC / name, OUT / 'assets' / name)
    (OUT / '.nojekyll').touch()
    root_pages()
    for l in LANGS:
        home(l)
        help_pages(l)
        policy_pages(l)
        support_page(l)
    urls = [BASE + '/'] + [BASE + '/' + p.relative_to(OUT).parent.as_posix() + '/'
                           for p in sorted(OUT.glob('*/**/index.html'))] + [BASE + '/sv/', BASE + '/en/']
    urls = sorted(set(urls))
    (OUT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                     + ''.join(f'<url><loc>{e(x)}</loc><lastmod>{LASTMOD}</lastmod></url>' for x in urls) + '</urlset>\n')
    (OUT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n')
    print(f'Built {len(urls)} pages in {OUT}')


if __name__ == '__main__':
    main()
