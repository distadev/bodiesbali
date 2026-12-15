#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate every static page of bodiesbali.com (EN + FR), the SEO files and the patched home/app.js.

Run from anywhere:  python3 tools/build_pages.py
Inputs : tools/data.json (extracted from the original app.js), tools/src/* (untouched originals)
Outputs: everything under dist/
"""
import re
import sys

sys.path.insert(0, str(__import__('pathlib').Path(__file__).parent))
from lib import *  # noqa: E402,F401,F403
import pages  # noqa: E402


# ----------------------------------------------------------------------------
# Home pages (EN at /, FR at /fr/): same markup as before, new head + nav + paths
# ----------------------------------------------------------------------------

HOME_META = {
    'en': ('Lymphatic Drainage & Madero Therapy Uluwatu | BODIES Bali',
           'Lymphatic drainage and madero therapy in Ungasan, Uluwatu. Lymphatic Slimming, Lymphatic Harmony and Madero Therapy. Book online or on WhatsApp.'),
    'fr': ('Drainage lymphatique & madérothérapie Uluwatu | BODIES Bali',
           'Drainage lymphatique et madérothérapie à Ungasan, Uluwatu : Lymphatic Slimming, Lymphatic Harmony et Madero Therapy. Réservez en ligne ou sur WhatsApp.'),
}


def home_nav(lang):
    S = (lambda en, fr: en if lang == 'en' else fr)
    items = [
        (P('treatments', lang), 'navTreat', S('Treatments', 'Nos soins')),
        (P('packages', lang), 'navPackages', S('Packages', 'Nos forfaits')),
        (P('studio', lang), 'navStudio', S('The studio', 'Notre studio')),
        ('#reviews', 'navReviews', S('Reviews', 'Avis')),
        (P('faq', lang), 'navFaq', 'FAQ'),
        (P('visit', lang), 'navVisit', S('Visit us', 'Nous trouver')),
    ]
    links = ''.join(f'<a href="{h}" data-t="{k}">{t}</a>' for h, k, t in items)
    return f'<nav id="nav" aria-label="{S("Main navigation", "Navigation principale")}">{links}</nav>'


def build_home(lang):
    src = (SRC / 'index.original.html').read_text(encoding='utf-8')
    body = src[src.index('<body>'):]
    body = body.replace('<body>', f'<body data-page-lang="{lang}">', 1)
    # root-relative paths so the page works from /fr/ too
    body = body.replace('src="assets/', 'src="/assets/').replace('data-src="assets/', 'data-src="/assets/')
    body = body.replace('href="assets/', 'href="/assets/').replace('poster="assets/', 'poster="/assets/')
    body = re.sub(r'<script src="app\.js\?v=[^"]*"', f'<script src="/app.js?v={APP_V}"', body)
    body = re.sub(r'<nav id="nav".*?</nav>', lambda m: home_nav(lang), body, count=1, flags=re.S)
    body = body.replace('href="#home"', f'href="{P("home", lang)}"', 1)
    if lang == 'fr':
        def swap(m):
            key = m.group(4)
            val = FR.get(key)
            return m.group(0) if val is None else f'{m.group(1)}{val}{m.group(6)}'
        body = re.sub(r'(<(\w+)\b([^>]*?)\sdata-t="([^"]+)"([^>]*)>)(.*?)(</\2>)',
                      lambda m: (m.group(1) + FR[m.group(4)] + m.group(7)) if m.group(4) in FR else m.group(0),
                      body, flags=re.S)
        d = D['descriptions']
        body = re.sub(r'alt="[^"]*"(\s[^>]*?data-alt="(\w+)")',
                      lambda m: f'alt="{e(d[m.group(2)][1])}"{m.group(1)}' if m.group(2) in d else m.group(0), body)
        body = body.replace('<span class="language-code" aria-hidden="true">EN</span>',
                            '<span class="language-code" aria-hidden="true">FR</span>')
        body = body.replace('<option value="fr" lang="fr">', '<option value="fr" lang="fr" selected>')
    title, desc = HOME_META[lang]
    head = head_html(lang, 'home', title, desc, [business_ld(lang)])
    return head + body


# ----------------------------------------------------------------------------
# app.js patches (kept minimal and explicit)
# ----------------------------------------------------------------------------

def patch_app():
    s = (SRC / 'app.original.js').read_text(encoding='utf-8')

    def sub(old, new, count=1):
        nonlocal s
        if old not in s:
            raise SystemExit(f'app.js patch anchor not found: {old[:60]!r}')
        s = s.replace(old, new, count)

    # 1. the language of the page decides the starting language (EN at /, FR at /fr/)
    sub("let lang='en';", "let lang=document.body.dataset.pageLang||'en';")
    # 2. only Indonesian / Russian are restored from storage; EN and FR have their own URLs
    sub("  if (languageCodes.includes(savedLanguage)) lang = savedLanguage;",
        "  if (savedLanguage === 'id' || savedLanguage === 'ru') lang = savedLanguage;")
    # 3. EN <-> FR switch navigates between the two home pages
    sub("""document.querySelector('#language').addEventListener('change', event => {
  lang = event.currentTarget.value;
  try{localStorage.setItem('bodies-language',lang)}catch{}
  applyLanguage();
});""", """const homePages = {en: '/', fr: '/fr/'};
document.querySelector('#language').addEventListener('change', event => {
  const next = event.currentTarget.value;
  try{localStorage.setItem('bodies-language',next)}catch{}
  if (homePages[next] && location.pathname !== homePages[next]) {
    location.href = homePages[next] + location.hash;
    return;
  }
  lang = next;
  applyLanguage();
});""")
    # 4. card photos use a root-relative path
    sub("assets/${photo}?v=original", "/assets/${photo}?v=original")
    # 5. nav label for the new Packages link (EN comes from the page itself)
    for old, new in (('"navTreat": "Nos soins",', '"navTreat": "Nos soins",\n  "navPackages": "Nos forfaits",'),
                     ('"navTreat": "Perawatan",', '"navTreat": "Perawatan",\n  "navPackages": "Paket",'),
                     ('"navTreat": "Наши процедуры",', '"navTreat": "Наши процедуры",\n  "navPackages": "Пакеты",')):
        sub(old, new)
    # 6. FR versions of the two FAQ entries that only existed in English
    q, a = pages.FAQ_EXTRA['book_fr']
    def fill_null(anchor, question, answer):
        nonlocal s
        p = s.index(anchor)
        n1 = s.index('null', p)
        s = s[:n1] + json.dumps(question, ensure_ascii=False) + s[n1 + 4:]
        p2 = s.index('null', n1 + len(question))
        s = s[:p2] + json.dumps(answer, ensure_ascii=False) + s[p2 + 4:]
    fill_null('How do I book or change an appointment?', q, a)
    pq = 'Proposez-vous des forfaits ?'
    pa = ('<p>Oui. Nous proposons des forfaits de <strong>3, 5 ou 10 séances</strong>. '
          '<a class="text-link" href="#packages">Consultez nos forfaits</a> pour connaître les tarifs selon le soin et la durée.</p>')
    fill_null('Do you offer treatment packages?', pq, pa)
    # 7. EN versions of the FAQ / recommendation entries that only existed in French
    dq, da = pages.FAQ_EXTRA['diff']['en']
    fq, fa = pages.FAQ_EXTRA['freq']['en']
    en_block = ("  if (i === 0) {\n"
                f"    questions.unshift([{json.dumps(dq, ensure_ascii=False)}, {json.dumps(da, ensure_ascii=False)}]);\n"
                f"    questions.splice(2, 0, [{json.dumps(fq, ensure_ascii=False)}, {json.dumps(fa, ensure_ascii=False)}]);\n"
                "  }\n")
    sub("  renderAnswerList('questions', i === 3 ? russianFaqs : questions);", en_block + "  renderAnswerList('questions', i === 3 ? russianFaqs : questions);")
    ret = ('<p>Lymphatic Harmony and Lymphatic Slimming both support lymphatic circulation and can help ease feelings of swelling and heaviness.</p>'
           '<p>Choose Lymphatic Harmony if you prefer a gentle, soothing approach, or Lymphatic Slimming if you prefer more dynamic drainage combined with sculpting movements.</p>')
    sub("  if (i === 3) recommendations.splice(1, 0,",
        f"  if (i === 0) recommendations.splice(1, 0, ['I retain water', {json.dumps(ret, ensure_ascii=False)}]);\n  if (i === 3) recommendations.splice(1, 0,")
    (ROOT / 'app.js').write_text(s, encoding='utf-8')


# ----------------------------------------------------------------------------
# SEO files
# ----------------------------------------------------------------------------

def sitemap():
    urls = ''
    for key in PATHS:
        alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{url(key, l)}"/>' for l in LANGS)
        alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{url(key, "en")}"/>'
        for l in LANGS:
            urls += f'<url><loc>{url(key, l)}</loc><lastmod>{LASTMOD}</lastmod>{alts}</url>\n'
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            f'{urls}</urlset>\n')


def llms_txt():
    lines = ['# BODIES – Madero & Massage', '',
             '> Specialised body care studio in Ungasan, Uluwatu (Bali): lymphatic drainage and maderotherapy. Open Monday to Saturday, 10:00–20:00.',
             '', '## Treatments', '']
    for tid in ORDER:
        lines.append(f'- [{treat_name(tid)}]({url(tid, "en")}): {treat_text(tid, "en").split(". ")[0].rstrip(".")}.')
    lines += ['', '## Information', '',
              f'- [All treatments]({url("treatments", "en")}): prices and add-ons',
              f'- [Packages]({url("packages", "en")}): 3, 5 or 10 sessions',
              f'- [FAQ]({url("faq", "en")}): pressure, bruising, 60 vs 90 minutes, preparation, payment, cancellations',
              f'- [The studio]({url("studio", "en")}): the studio and guest reviews',
              f'- [Visit us]({url("visit", "en")}): address, hours, directions', '',
              '## Book', '',
              f'- [Online booking (Fresha)]({BOOK})',
              f'- [WhatsApp]({WA})', '',
              '## Français', '',
              f'- [Accueil]({url("home", "fr")})',
              f'- [Nos soins]({url("treatments", "fr")})',
              f'- [FAQ]({url("faq", "fr")})', '']
    return '\n'.join(lines)


ROBOTS = f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n'


def main():
    # pages.css additions for the closing contact block
    css = (ROOT / 'pages.css').read_text(encoding='utf-8')
    marker = '/* closing block */'
    if marker not in css:
        css += f'\n{marker}\n.visit.closing .button{{background:#fff;color:var(--accent)}}\n.visit.closing a.apple{{display:table;margin-top:.35rem}}\n'
        (ROOT / 'pages.css').write_text(css, encoding='utf-8')

    count = 0
    for lang in LANGS:
        write(P('home', lang), build_home(lang)); count += 1
        write(P('treatments', lang), pages.page_hub(lang)); count += 1
        for tid in ORDER:
            write(P(tid, lang), pages.page_treatment(tid, lang)); count += 1
        write(P('packages', lang), pages.page_packages(lang)); count += 1
        write(P('faq', lang), pages.page_faq(lang)); count += 1
        write(P('studio', lang), pages.page_studio(lang)); count += 1
        write(P('visit', lang), pages.page_visit(lang)); count += 1
    patch_app()
    (ROOT / 'sitemap.xml').write_text(sitemap(), encoding='utf-8')
    (ROOT / 'robots.txt').write_text(ROBOTS, encoding='utf-8')
    (ROOT / 'llms.txt').write_text(llms_txt(), encoding='utf-8')
    print(f'{count} pages written + app.js, sitemap.xml, robots.txt, llms.txt')


if __name__ == '__main__':
    main()
