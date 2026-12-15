# -*- coding: utf-8 -*-
"""Shared helpers for the BODIES static page generator."""
import html
import json
import re
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parent / 'dist'
SRC = HERE / 'src'
D = json.loads((HERE / 'data.json').read_text(encoding='utf-8'))
FR = D['fr']

SITE = 'https://bodiesbali.com'
BOOK = 'https://www.fresha.com/a/bodies-bali-jl-toya-ning-ii-kabupaten-de-badung-jalan-toya-ning-ii-ishqbvao/all-offer?menu=true&share=true&pId=2752311'
WA = 'https://wa.me/628135973253'
GMAPS = 'https://maps.app.goo.gl/JFseWPbYgan6T5RZA?g_st=ic'
AMAPS = 'https://maps.apple/p/ooXBszB9FB_3B6'
IG = 'https://www.instagram.com/bodiesbali/'
TT = 'https://www.tiktok.com/@bodiesbali'
FRESHA_PAGE = 'https://www.fresha.com/a/bodies-bali-jl-toya-ning-ii-kabupaten-de-badung-jalan-toya-ning-ii-ishqbvao'
ADDRESS = 'Jl. Toya Ning II No.99, Ungasan, Bali'
OG_IMAGE = SITE + '/assets/og-bodies.jpg'
LASTMOD = '2026-12-14'
CSS_V = 'equal-treatment-cards'
APP_V = 'static-pages'

LANGS = ('en', 'fr')
IDX = {'en': 0, 'fr': 1}

# page key -> {lang: path}
PATHS = {
    'home': {'en': '/', 'fr': '/fr/'},
    'treatments': {'en': '/treatments/', 'fr': '/fr/soins/'},
    'slim': {'en': '/treatments/lymphatic-slimming/', 'fr': '/fr/soins/lymphatic-slimming/'},
    'harmony': {'en': '/treatments/lymphatic-harmony/', 'fr': '/fr/soins/lymphatic-harmony/'},
    'madero': {'en': '/treatments/madero-therapy/', 'fr': '/fr/soins/madero-therapy/'},
    'glute': {'en': '/treatments/glute-sculpt/', 'fr': '/fr/soins/glute-sculpt/'},
    'packages': {'en': '/packages/', 'fr': '/fr/forfaits/'},
    'faq': {'en': '/faq/', 'fr': '/fr/faq/'},
    'studio': {'en': '/studio/', 'fr': '/fr/studio/'},
    'visit': {'en': '/visit/', 'fr': '/fr/nous-trouver/'},
}
ORDER = ['slim', 'harmony', 'madero', 'glute']
TREAT = {t['id']: t for t in D['treatments']}
PHOTO = {
    'slim': 'card-lymphatic-slimming.webp',
    'harmony': 'card-lymphatic-harmony.webp',
    'madero': 'card-madero-therapy-roller.webp',
    'glute': 'card-glute-sculpt.webp',
}
ALT = {
    'slim': ('Hands performing a lymphatic drainage massage on the abdomen',
             'Mains réalisant un drainage lymphatique sur l’abdomen'),
    'harmony': ('Hands applying powder during a gentle manual lymphatic drainage on the abdomen',
                'Mains appliquant de la poudre lors d’un drainage lymphatique manuel doux sur l’abdomen'),
    'madero': ('A wooden roller used for a Madero Therapy massage on the leg',
               'Un rouleau en bois utilisé pour un massage de madérothérapie sur la jambe'),
    'glute': ('A wooden tool and hands massaging the glute area',
              'Un outil en bois et des mains pour un massage des fessiers'),
}
ADDON_PHOTO = ['card-lymphatic-face.webp', 'card-face-madero.webp', 'card-glute-addon.webp']
ADDON_ALT = [
    ('Gentle lymphatic massage of the face', 'Massage lymphatique doux du visage'),
    ('A wooden tool used for a facial Madero massage', 'Un outil en bois utilisé pour un massage madéro du visage'),
    ('A long wooden tool used for a glute sculpting massage', 'Un long outil en bois utilisé pour un massage sculptant des fessiers'),
]
PACKAGE_PRICES = {
    'slim': [(60, [890000, 1400000, 2640000]), (90, [1270000, 1990000, 3760000])],
    'harmony': [(60, [1050000, 1660000, 3120000]), (90, [1430000, 2250000, 4240000])],
    'madero': [(60, [1270000, 1990000, 3760000]), (90, [1620000, 2550000, 4800000])],
    'glute': [(45, [950000, 1490000, 2800000])],
}
SESSION_COUNTS = [3, 5, 10]


def e(s):
    return html.escape(s, quote=True)


def money(n, lang):
    s = f'{n:,}'
    return s.replace(',', '\u202f') if lang == 'fr' else s


def P(key, lang):
    return PATHS[key][lang]


def url(key, lang):
    return SITE + PATHS[key][lang]


def english_strings():
    """EN strings keyed by data-t, read from the original index.html (same as the site's own `english`)."""
    src = (SRC / 'index.original.html').read_text(encoding='utf-8')
    out = {}
    for m in re.finditer(r'<(\w+)\b[^>]*?\sdata-t="([^"]+)"[^>]*>(.*?)</\1>', src, re.S):
        out.setdefault(m.group(2), m.group(3))
    return out


EN = english_strings()


def tr(key, lang):
    """UI string by data-t key."""
    if lang == 'fr':
        return FR.get(key) or EN[key]
    return EN[key]


def treat_name(tid):
    return TREAT[tid]['name']


def treat_text(tid, lang):
    return TREAT[tid]['text'][IDX[lang]]


def rates_html(tid, lang):
    items = ''.join(
        f'<li>{m} min · <strong>IDR {money(p, lang)}</strong></li>' for m, p in TREAT[tid]['rates'])
    return f'<ul class="rates">{items}</ul>'


def min_price(tid):
    return min(p for _, p in TREAT[tid]['rates'])


def ld_script(obj):
    data = json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    return f'<script type="application/ld+json">{data}</script>'


def business_ld(lang):
    desc = {
        'en': 'Specialised body care studio in Ungasan, Uluwatu (Bali) offering lymphatic drainage and maderotherapy.',
        'fr': 'Studio de soins du corps à Ungasan, Uluwatu (Bali), spécialisé dans le drainage lymphatique et la madérothérapie.',
    }[lang]
    return {
        '@context': 'https://schema.org',
        '@type': 'HealthAndBeautyBusiness',
        '@id': SITE + '/#business',
        'name': 'BODIES – Madero & Massage',
        'url': SITE + '/',
        'description': desc,
        'image': OG_IMAGE,
        'logo': SITE + '/assets/bodies-mark.png',
        'telephone': '+62 813 5973 253',
        'address': {
            '@type': 'PostalAddress',
            'streetAddress': 'Jl. Toya Ning II No.99',
            'addressLocality': 'Ungasan',
            'addressRegion': 'Bali',
            'addressCountry': 'ID',
        },
        'areaServed': 'Uluwatu, Bali',
        'openingHoursSpecification': [{
            '@type': 'OpeningHoursSpecification',
            'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'],
            'opens': '10:00',
            'closes': '20:00',
        }],
        'hasMap': GMAPS,
        'sameAs': [IG, TT, GMAPS],
    }


def breadcrumb_ld(items):
    return {
        '@context': 'https://schema.org',
        '@type': 'BreadcrumbList',
        'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': name, 'item': link}
            for i, (name, link) in enumerate(items)
        ],
    }


def head_html(lang, key, title, desc, ld=None, og_type='website'):
    canonical = url(key, lang)
    alts = ''.join(
        f'<link rel="alternate" hreflang="{l}" href="{url(key, l)}">' for l in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{url(key, "en")}">'
    locale = 'en_US' if lang == 'en' else 'fr_FR'
    other = 'fr_FR' if lang == 'en' else 'en_US'
    og_alt = {
        'en': 'Wooden maderotherapy tools on a stone at BODIES',
        'fr': 'Outils de madérothérapie en bois posés sur une pierre chez BODIES',
    }[lang]
    ld_html = ''.join(ld_script(o) for o in (ld or []))
    return f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canonical}">
{alts}
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#faf8f3">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="BODIES – Madero &amp; Massage">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="{locale}">
<meta property="og:locale:alternate" content="{other}">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(og_alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{OG_IMAGE}">
<meta name="twitter:image:alt" content="{e(og_alt)}">
<link rel="icon" type="image/png" href="/assets/bodies-mark.png">
<link rel="stylesheet" href="/style.css?v={CSS_V}">
<link rel="stylesheet" href="/pages.css?v={APP_V}">
{ld_html}
</head>
'''


NAV_ITEMS = [
    ('treatments', 'navTreat', 'Treatments', 'Nos soins'),
    ('packages', 'navPackages', 'Packages', 'Nos forfaits'),
    ('studio', 'navStudio', 'The studio', 'Notre studio'),
    ('faq', 'navFaq', 'FAQ', 'FAQ'),
    ('visit', 'navVisit', 'Visit us', 'Nous trouver'),
]


def section_of(key):
    return 'treatments' if key in ORDER else key


def header_html(lang, key):
    S = (lambda en, fr: en if lang == 'en' else fr)
    current = section_of(key)
    links = ''
    for k, _dk, en, fr in NAV_ITEMS:
        cur = ' aria-current="page"' if k == current else ''
        links += f'<a href="{P(k, lang)}"{cur}>{S(en, fr)}</a>'
    switch = ''
    for l in LANGS:
        cur = ' aria-current="true"' if l == lang else ''
        switch += f'<a href="{P(key, l)}" lang="{l}" hreflang="{l}"{cur}>{l.upper()}</a>'
    return f'''<body>
<a class="skip" href="#main">{S('Skip to content', 'Aller au contenu')}</a>
<header>
<a class="brand" href="{P('home', lang)}" aria-label="BODIES – Madero &amp; Massage"><img src="/assets/bodies-mark.png" width="40" height="40" alt=""><span class="brand-name"><img class="brand-wordmark" src="/assets/bodies-wordmark.png" width="629" height="152" alt="BODIES"><img class="brand-subtitle" src="/assets/bodies-wordmark-subtitle.png" width="430" height="53" alt="Madero &amp; Massage"></span></a><nav id="nav" aria-label="{S('Main navigation', 'Navigation principale')}">{links}</nav><div class="nav-actions"><div class="lang-switch" role="group" aria-label="{S('Language', 'Langue')}">{switch}</div><a href="{e(BOOK)}" target="_blank" rel="noopener" class="button small booking">{S('Book Now', 'Réserver')}</a><button id="menu" aria-expanded="false" aria-controls="nav" aria-label="{S('Open menu', 'Ouvrir le menu')}"><span></span><span></span></button></div>
</header>
'''


SOCIAL_SVG = (
    f'<a href="{IG}" target="_blank" rel="noopener" aria-label="Instagram" title="Instagram"><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.6" cy="6.6" r="1" fill="currentColor" stroke="none"/></svg></a>'
    f'<a href="{TT}" target="_blank" rel="noopener" aria-label="TikTok" title="TikTok"><svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M14 3h3c.3 2.1 1.5 3.4 4 3.7v3.1a8 8 0 0 1-4-1.3v7.1a5.5 5.5 0 1 1-5.5-5.5h.8v3.2l-.8-.1a2.4 2.4 0 1 0 2.4 2.4V3z"/></svg></a>'
)


def closing_html(lang):
    S = (lambda en, fr: en if lang == 'en' else fr)
    return f'''<section class="visit section closing" aria-labelledby="visit-title">
  <div><h2 id="visit-title">BODIES - Madero &amp; Massage</h2><p class="fine">{tr('hours', lang)}</p>
    <address>{ADDRESS}</address>
    <a class="text-link" href="{GMAPS}" target="_blank" rel="noopener">{tr('directions', lang)}</a>
    <a class="text-link apple" href="{AMAPS}" target="_blank" rel="noopener">{tr('appleDirections', lang)}</a>
    <div class="visit-socials">{SOCIAL_SVG}</div>
  </div>
  <div class="actions"><a href="{e(BOOK)}" target="_blank" rel="noopener" class="button booking">{S('Book Now', 'Réserver')}</a><a href="{WA}" target="_blank" rel="noopener" class="text-link whatsapp">WhatsApp</a></div>
</section>
'''


def crumbs_html(lang, items):
    """items: list of (label, href or None)."""
    S = (lambda en, fr: en if lang == 'en' else fr)
    lis = ''
    for label, href in items:
        if href:
            lis += f'<li><a href="{href}">{e(label)}</a></li>'
        else:
            lis += f'<li aria-current="page">{e(label)}</li>'
    return f'<nav class="crumbs" aria-label="{S("Breadcrumb", "Fil d’Ariane")}"><ol>{lis}</ol></nav>'


def hero_html(lang, crumbs, h1, lead, actions=True, wide=False):
    S = (lambda en, fr: en if lang == 'en' else fr)
    act = ''
    if actions:
        act = (f'<div class="actions"><a href="{e(BOOK)}" target="_blank" rel="noopener" class="button booking">{S("Book Now", "Réserver")}</a>'
               f'<a href="{WA}" target="_blank" rel="noopener" class="text-link whatsapp">{S("Ask us on WhatsApp", "Écrivez-nous sur WhatsApp")}</a></div>')
    cls = 'page-title wide' if wide else 'page-title'
    return f'''<div class="page-hero">
{crumbs_html(lang, crumbs)}
<h1 class="{cls}">{h1}</h1>
<p class="page-lead">{lead}</p>
{act}
</div>
'''


def page_doc(lang, key, title, desc, main_html, ld=None, closing=True):
    body = header_html(lang, key)
    body += f'<main id="main" tabindex="-1">\n{main_html}\n'
    if closing:
        body += closing_html(lang)
    body += '</main>\n<script src="/nav.js" defer></script>\n</body></html>\n'
    return head_html(lang, key, title, desc, ld) + body


def write(path, content):
    target = ROOT / path.lstrip('/')
    if path.endswith('/'):
        target = target / 'index.html'
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding='utf-8')
    return target
