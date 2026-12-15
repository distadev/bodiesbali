# -*- coding: utf-8 -*-
"""Page builders for the BODIES static pages (EN + FR)."""
from lib import *

# ----------------------------------------------------------------------------
# FAQ + recommendation content (texts taken from app.js; the few entries that
# only existed in one language were translated and are flagged in the README)
# ----------------------------------------------------------------------------

FAQ_EXTRA = {
    'diff': {
        'en': ('What’s the difference between Lymphatic Slimming and Lymphatic Harmony?',
               '<p>Both treatments aim to stimulate lymphatic circulation and ease feelings of swelling and heaviness. The main difference is the technique.</p>'
               '<p><strong>Lymphatic Harmony</strong> is performed with powder, using soft, slow and precise movements. It is a delicate, relaxing approach.</p>'
               '<p><strong>Lymphatic Slimming</strong> is performed with oil, using more dynamic, rhythmic and sculpting movements. It is a more stimulating approach to lymphatic drainage, combined with work on the body’s contours.</p>'),
        'fr': ('Quelles sont les différences entre le Slimming et le Harmony ?',
               '<p>Ces deux soins visent à stimuler la circulation lymphatique et à atténuer les sensations de gonflement et de lourdeur. Leur principale différence réside dans la technique utilisée.</p>'
               '<p>Le <strong>Lymphatic Harmony</strong> est réalisé avec de la poudre, à travers des mouvements doux, lents et précis. Il privilégie une approche délicate et relaxante.</p>'
               '<p>Le <strong>Lymphatic Slimming</strong> est réalisé avec de l’huile, à travers des mouvements plus dynamiques, rythmés et sculptants. Il offre une approche plus stimulante du drainage lymphatique, associée à un travail sur les contours du corps.</p>'),
    },
    'freq': {
        'en': ('How often can I have your treatments?',
               '<p>How often you come depends on your goals, your sensitivity and the treatment you choose.</p>'
               '<p><strong>Lymphatic drainage</strong>: one to two sessions a week can be considered, then spaced out according to your needs.<br>'
               '<strong>Madero Therapy</strong>: we suggest one to two sessions a week, ideally leaving 48 to 72 hours between sessions so the tissues can recover.</p>'
               '<p>For regular maintenance, sessions can be spaced further apart.</p>'
               '<p>Our team can advise you on the frequency that suits you best.</p>'),
        'fr': ('À quelle fréquence puis-je recevoir vos soins ?',
               '<p>La fréquence des séances dépend de vos objectifs, de votre sensibilité et du soin choisi.</p>'
               '<p><strong>Drainage lymphatique</strong> : une à deux séances par semaine peuvent être envisagées, puis espacées selon vos besoins.<br>'
               '<strong>Madérothérapie</strong> : nous suggérons une à deux séances par semaine, en laissant idéalement 48 à 72 heures entre chaque séance pour permettre aux tissus de récupérer.</p>'
               '<p>Pour un entretien régulier, les séances peuvent être davantage espacées.</p>'
               '<p>Notre équipe peut vous conseiller sur la fréquence la plus adaptée à vos besoins.</p>'),
    },
    # FR versions of two entries that only existed in English on the home page
    'book_fr': ('Comment réserver ou modifier un rendez-vous ?',
                '<p>Réservez en ligne via Fresha ou contactez-nous sur WhatsApp. Les annulations et les demandes de modification doivent nous parvenir au moins 12 heures avant le début du rendez-vous.</p>'),
}


def faq_items(lang):
    """Ordered list of (key, question, answer_html)."""
    i = IDX[lang]
    base = D['faqs']  # [q_en, q_fr, a_en, a_fr]

    def pick(n):
        q = base[n][i] or None
        a = base[n][i + 2] or None
        return q, a

    items = []
    items.append(('diff',) + FAQ_EXTRA['diff'][lang])
    q, a = pick(0)
    items.append(('duration', q, a))
    items.append(('freq',) + FAQ_EXTRA['freq'][lang])
    for key, n in (('hurt', 1), ('prepare', 2), ('men', 3), ('home', 4)):
        q, a = pick(n)
        items.append((key, q, a))
    q, a = pick(5)
    if not q:
        q, a = FAQ_EXTRA['book_fr']
    items.append(('book', q, a))
    q, a = pick(6)
    if not q:
        q = 'Proposez-vous des forfaits ?'
        a = ('<p>Oui. Nous proposons des forfaits de <strong>3, 5 ou 10 séances</strong>. '
             '<a class="text-link" href="#packages">Consultez nos forfaits</a> pour connaître les tarifs selon le soin et la durée.</p>')
    items.append(('packages', q, a))
    q, a = pick(7)
    items.append(('payment', q, a))
    out = []
    for key, q, a in items:
        a = a.replace('href="#packages"', f'href="{P("packages", lang)}"')
        out.append((key, q, a))
    return out


def faq_dict(lang):
    return {k: (q, a) for k, q, a in faq_items(lang)}


def details_html(items, open_first=False):
    """items: (question, answer_html). Same markup as the accordion in app.js."""
    out = ''
    for n, (q, a) in enumerate(items):
        out += (f'<details><summary>{q}</summary><div class="guidance-answer">{a}</div></details>')
    return f'<div class="guidance-list">{out}</div>'


def care_topics(lang):
    if lang == 'fr':
        return [
            ('J’ai subi une opération récemment', [
                'Après une intervention chirurgicale, le drainage lymphatique manuel peut accompagner la récupération en favorisant la circulation lymphatique et en aidant à réduire les œdèmes.',
                'L’accord de votre chirurgien est indispensable avant de commencer les séances. Une fois cet accord obtenu, contactez-nous afin d’adapter le soin à vos besoins et aux recommandations médicales.']),
            ('J’ai un lipœdème', [
                'Grâce à ses mouvements doux, lents et précis, ce drainage lymphatique manuel peut contribuer à atténuer les sensations d’inconfort et de lourdeur associées au lipœdème. La pression est adaptée à votre sensibilité afin de respecter les zones douloureuses.',
                'Ce soin s’inscrit en complément d’une prise en charge médicale adaptée.']),
        ]
    return [
        ('After surgery', [
            'Before booking, ask your surgeon whether gentle massage is appropriate for your recovery and when to start. Once cleared, contact us to discuss a gentle session and any areas to avoid.']),
        ('Lipedema', [
            'If your healthcare professional recommends gentle massage, contact us to discuss Lymphatic Harmony and the pressure that feels right for you. This session is for comfort alongside your medical care.']),
    ]


def care_items(lang):
    S = (lambda en, fr: en if lang == 'en' else fr)
    talk = S('Talk to our team', 'Parler à notre équipe')
    out = []
    for title, paras in care_topics(lang):
        body = ''.join(f'<p>{p}</p>' for p in paras)
        body += f'<p><a class="text-link" href="{WA}" target="_blank" rel="noopener">{talk}</a></p>'
        out.append((title, body))
    return out


def choose_items(lang):
    """'What brings you in?' items with a link to each treatment page."""
    S = (lambda en, fr: en if lang == 'en' else fr)
    view = S('View treatment', 'Voir le soin')

    def treat(tid):
        return (f'<strong>{treat_name(tid)}</strong><p>{treat_text(tid, lang)}</p>'
                f'<p><a class="text-link" href="{P(tid, lang)}">{view}</a></p>')

    labels = {
        'slim': S('Heavy-feeling legs', FR['c1']),
        'madero': S('A sculpting treatment', FR['c2']),
        'harmony': S('A soft, relaxing massage', FR['c3']),
        'glute': S('Focused glute care', FR['c4']),
    }
    retention = S(
        '<p>Lymphatic Harmony and Lymphatic Slimming both support lymphatic circulation and can help ease feelings of swelling and heaviness.</p>'
        '<p>Choose Lymphatic Harmony if you prefer a gentle, soothing approach, or Lymphatic Slimming if you prefer more dynamic drainage combined with sculpting movements.</p>',
        '<p>Le Lymphatic Harmony et le Lymphatic Slimming favorisent tous deux la circulation lymphatique et peuvent aider à atténuer les sensations de gonflement et de lourdeur.</p>'
        '<p>Optez pour le Lymphatic Harmony si vous recherchez une approche douce et apaisante, ou pour le Lymphatic Slimming si vous préférez un drainage plus dynamique, associé à des manœuvres sculptantes.</p>')
    items = [
        (labels['slim'], treat('slim')),
        (S('I retain water', 'Je fais de la rétention d’eau'), retention),
        (labels['madero'], treat('madero')),
        (labels['harmony'], treat('harmony')),
        (labels['glute'], treat('glute')),
    ]
    return items + care_items(lang)


# ----------------------------------------------------------------------------
# Shared blocks
# ----------------------------------------------------------------------------

def treatment_card(tid, lang, compact=False):
    S = (lambda en, fr: en if lang == 'en' else fr)
    alt = ALT[tid][IDX[lang]]
    cls = 't-card compact nodesc' if compact else 't-card'
    return f'''<article class="{cls}">
<a class="t-card-media" href="{P(tid, lang)}" tabindex="-1" aria-hidden="true"><img src="/assets/{PHOTO[tid]}" width="960" height="960" alt="" loading="lazy" decoding="async"></a>
<div class="t-card-body"><h3><a href="{P(tid, lang)}">{treat_name(tid)}</a></h3>{rates_html(tid, lang)}<p>{treat_text(tid, lang)}</p><a class="text-link" href="{P(tid, lang)}">{S('View treatment', 'Voir le soin')}</a></div>
</article>'''


def addons_html(lang, skip_glute=False):
    S = (lambda en, fr: en if lang == 'en' else fr)
    cards = ''
    for n, a in enumerate(D['addOns']):
        if skip_glute and n == 2:
            continue
        name, price, mins = a[0], a[1], 20
        text = a[2 + IDX[lang]]
        cards += f'''<article class="t-card compact">
<div class="t-card-media"><img src="/assets/{ADDON_PHOTO[n]}" width="960" height="960" alt="{e(ADDON_ALT[n][IDX[lang]])}" loading="lazy" decoding="async"></div>
<div class="t-card-body"><h3>{name}</h3><ul class="rates"><li>{mins} min · <strong>IDR {money(price, lang)}</strong></li></ul><p>{text}</p></div>
</article>'''
    return f'<div class="t-grid">{cards}</div>'


def packages_table(tid, lang):
    S = (lambda en, fr: en if lang == 'en' else fr)
    head = ''.join(f'<th scope="col">{n} {S("sessions", "séances")}</th>' for n in SESSION_COUNTS)
    rows = ''
    for mins, prices in PACKAGE_PRICES[tid]:
        cells = ''.join(f'<td>IDR {money(p, lang)}</td>' for p in prices)
        rows += f'<tr><th scope="row">{mins} min</th>{cells}</tr>'
    return (f'<div class="table-wrap"><table class="pkg-table"><caption>{treat_name(tid)}</caption>'
            f'<thead><tr><th scope="col">{S("Duration", "Durée")}</th>{head}</tr></thead><tbody>{rows}</tbody></table></div>')


def wa_link(lang, label=None):
    S = (lambda en, fr: en if lang == 'en' else fr)
    return f'<a class="text-link" href="{WA}" target="_blank" rel="noopener">{label or S("Ask us on WhatsApp", "Écrivez-nous sur WhatsApp")}</a>'


# ----------------------------------------------------------------------------
# Treatments hub
# ----------------------------------------------------------------------------

def page_hub(lang):
    S = (lambda en, fr: en if lang == 'en' else fr)
    title = S('Lymphatic Drainage & Madero Therapy in Uluwatu | BODIES',
              'Drainage lymphatique & madérothérapie à Uluwatu | BODIES')
    desc = S('Four body treatments in Ungasan, Uluwatu: Lymphatic Slimming, Lymphatic Harmony, Madero Therapy and Glute Sculpt. 45 to 90 minutes, prices in IDR.',
             'Quatre soins du corps à Ungasan, Uluwatu : Lymphatic Slimming, Lymphatic Harmony, Madero Therapy et Glute Sculpt. 45 à 90 minutes, tarifs en IDR.')
    crumbs = [(S('Home', 'Accueil'), P('home', lang)), (S('Treatments', 'Nos soins'), None)]
    h1 = S('Lymphatic drainage and madero therapy in Uluwatu',
           'Drainage lymphatique et madérothérapie à Uluwatu')
    lead = S(EN['heroText'], FR['heroText'])
    hero = hero_html(lang, crumbs, h1, lead, wide=True)

    lymph = ''.join(treatment_card(t, lang) for t in ('slim', 'harmony'))
    sculpt = ''.join(treatment_card(t, lang) for t in ('madero', 'glute'))
    main = hero + f'''<section class="page-section" aria-labelledby="body-treatments">
<h2 id="body-treatments">{S('Explore our treatments.', 'Découvrez nos soins.')}</h2>
<p class="prose muted">{tr('faceNote', lang).replace('#treatment-add-ons', '#add-ons')}</p>
<h3 class="group-title">{S('Lymphatic drainage', 'Drainage lymphatique')}</h3>
<div class="t-grid two">{lymph}</div>
<h3 class="group-title">{S('Sculpting', 'Sculptant')}</h3>
<div class="t-grid two">{sculpt}</div>
</section>
<section class="page-section tinted" id="add-ons" aria-labelledby="addons-title"><div class="inner">
<h2 id="addons-title">{S('Add-ons', 'Soins complémentaires')}</h2>
<p class="prose">{tr('addonCombine', lang)}</p>
{addons_html(lang)}
</div></section>
<section class="page-section" aria-labelledby="choose-title">
<h2 id="choose-title">{S('Which treatment is right for you?', FR['chooseTitle'])}</h2>
{details_html(choose_items(lang))}
<p class="fine-print">{S('Prefer to compare prices for several sessions? See our ', 'Vous souhaitez comparer les tarifs pour plusieurs séances ? Consultez nos ')}<a class="text-link" href="{P('packages', lang)}">{S('packages', 'forfaits')}</a>{S(' or read the ', ' ou la ')}<a class="text-link" href="{P('faq', lang)}">FAQ</a>.</p>
</section>'''
    ld = [breadcrumb_ld([(S('Home', 'Accueil'), url('home', lang)), (S('Treatments', 'Nos soins'), url('treatments', lang))]),
          {'@context': 'https://schema.org', '@type': 'ItemList',
           'name': S('BODIES treatments', 'Soins BODIES'),
           'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'name': treat_name(t), 'url': url(t, lang)}
                               for n, t in enumerate(ORDER)]}]
    return page_doc(lang, 'treatments', title, desc, main, ld)


# ----------------------------------------------------------------------------
# Individual treatment pages
# ----------------------------------------------------------------------------

TITLES = {
    'slim': {
        'title': ('Lymphatic Slimming Massage in Uluwatu | BODIES', 'Lymphatic Slimming, drainage lymphatique à Uluwatu | BODIES'),
        'h1': ('Lymphatic Slimming: dynamic lymphatic drainage in Uluwatu', 'Lymphatic Slimming : drainage lymphatique dynamique à Uluwatu'),
        'desc': ('Dynamic lymphatic drainage massage with body modelling and our signature oil. 60 or 90 min from IDR {p} at BODIES, Ungasan, Uluwatu.',
                 'Drainage lymphatique dynamique et modelage du corps à l’huile signature. 60 ou 90 min dès {p} IDR chez BODIES, Ungasan, Uluwatu.'),
        'service': ('Lymphatic drainage massage', 'Massage de drainage lymphatique'),
    },
    'harmony': {
        'title': ('Lymphatic Harmony: Manual Lymphatic Drainage | BODIES Uluwatu', 'Lymphatic Harmony, drainage lymphatique manuel | BODIES Uluwatu'),
        'h1': ('Lymphatic Harmony: gentle manual lymphatic drainage in Uluwatu', 'Lymphatic Harmony : drainage lymphatique manuel doux à Uluwatu'),
        'desc': ('Gentle manual lymphatic drainage (MLD) with powder, performed face up. 60 or 90 min from IDR {p} at BODIES, Ungasan, Uluwatu.',
                 'Drainage lymphatique manuel (DLM) doux et lent, pratiqué sans huile. 60 ou 90 min dès {p} IDR chez BODIES, Ungasan, Uluwatu.'),
        'service': ('Manual lymphatic drainage', 'Drainage lymphatique manuel'),
    },
    'madero': {
        'title': ('Madero Therapy in Uluwatu, Bali | BODIES', 'Madérothérapie à Uluwatu, Bali | BODIES'),
        'h1': ('Madero Therapy: wooden-tool sculpting massage in Uluwatu', 'Madero Therapy : massage sculptant aux outils en bois à Uluwatu'),
        'desc': ('Sculpting massage with wooden tools that works on body contours and skin texture. 60 or 90 min from IDR {p} at BODIES, Ungasan, Uluwatu.',
                 'Massage sculptant aux outils en bois pour travailler les contours du corps. 60 ou 90 min dès {p} IDR chez BODIES, Ungasan, Uluwatu.'),
        'service': ('Maderotherapy', 'Madérothérapie'),
    },
    'glute': {
        'title': ('Glute Sculpt Massage in Uluwatu | BODIES', 'Massage sculptant des fessiers à Uluwatu | BODIES'),
        'h1': ('Glute Sculpt: targeted glute massage in Uluwatu', 'Glute Sculpt : massage ciblé des fessiers à Uluwatu'),
        'desc': ('A 45-minute wooden-tool massage for the glutes with deep, rhythmic techniques. IDR {p} at BODIES, Ungasan, Uluwatu.',
                 'Massage de 45 minutes ciblé sur les fessiers, avec outils en bois. {p} IDR chez BODIES, Ungasan, Uluwatu.'),
        'service': ('Glute sculpting massage', 'Massage sculptant des fessiers'),
    },
}


def facts(tid, lang):
    S = (lambda en, fr: en if lang == 'en' else fr)
    mins = ' / '.join(str(m) for m, _ in TREAT[tid]['rates'])
    dur = S(f'{mins} min' if len(TREAT[tid]['rates']) == 1 else f'{mins.replace(" / ", " or ")} min',
            f'{mins} min' if len(TREAT[tid]['rates']) == 1 else f'{mins.replace(" / ", " ou ")} min')
    face = (S('The face (see our add-ons)', 'Le visage (voir nos soins complémentaires)'))
    oil = (S('Our own signature oil', 'Notre huile signature'))
    rows = {
        'slim': [(S('Duration', 'Durée'), dur),
                 (S('Technique', 'Technique'), S('Rhythmic drainage combined with body modelling', 'Drainage rythmé associé au modelage du corps')),
                 (S('Product', 'Produit'), oil),
                 (S('Pressure', 'Pression'), S('Firm', 'Ferme')),
                 (S('Not included', 'Non inclus'), face)],
        'harmony': [(S('Duration', 'Durée'), dur),
                    (S('Technique', 'Technique'), S('Manual lymphatic drainage (MLD): soft, slow and precise', 'Drainage lymphatique manuel : mouvements doux, lents et précis')),
                    (S('Product', 'Produit'), S('Powder, no oil', 'Poudre, sans huile')),
                    (S('Pressure', 'Pression'), S('Gentle', 'Douce')),
                    (S('Position', 'Position'), S('Face up throughout', 'Sur le dos pendant tout le soin')),
                    (S('Not included', 'Non inclus'), face)],
        'madero': [(S('Duration', 'Durée'), dur),
                   (S('Technique', 'Technique'), S('Lymphatic Slimming techniques with wooden tools', 'Techniques du Lymphatic Slimming avec outils en bois')),
                   (S('Product', 'Produit'), oil),
                   (S('Pressure', 'Pression'), S('Firm', 'Ferme')),
                   (S('Coverage', 'Zones travaillées'), S('60 min: up to two areas · 90 min: full body', '60 min : une à deux zones · 90 min : corps entier')),
                   (S('Not included', 'Non inclus'), face)],
        'glute': [(S('Duration', 'Durée'), dur),
                  (S('Technique', 'Technique'), S('Wooden tools with deep, rhythmic manual techniques', 'Outils en bois et techniques manuelles profondes et rythmées')),
                  (S('Product', 'Produit'), oil),
                  (S('Focus', 'Zone ciblée'), S('The glutes', 'Les fessiers')),
                  (S('Also available', 'Aussi disponible'), S('As a 20-minute add-on to a body treatment', 'En soin complémentaire de 20 minutes avec un soin du corps'))],
    }[tid]
    inner = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in rows)
    return f'<dl class="facts">{inner}</dl>'


def session_html(tid, lang):
    S = (lambda en, fr: en if lang == 'en' else fr)
    extra = ''
    if tid == 'harmony':
        extra = S(' The treatment is performed face up throughout, so you can fully relax.',
                  ' Le soin se déroule sur le dos du début à la fin, pour vous permettre de vous détendre pleinement.')
    return S(
        f'<p>When you arrive, we welcome you with a drink and a foot wash. Before your treatment, we take a moment to ask what you’d like from it, which areas you want to focus on and how you like your pressure. You are offered a refreshing drink afterwards.{extra}</p>'
        '<p>Please arrive about 10 minutes before your appointment so you can settle in without rushing.</p>',
        f'<p>À votre arrivée, nous vous accueillons avec une boisson et un bain de pieds. Avant le soin, nous prenons le temps de recueillir vos attentes, les zones que vous souhaitez privilégier et la pression que vous préférez. Une boisson rafraîchissante vous est proposée ensuite.{extra}</p>'
        '<p>Merci d’arriver environ 10 minutes avant votre rendez-vous pour vous installer sans vous presser.</p>')


def compare_html(tid, lang):
    S = (lambda en, fr: en if lang == 'en' else fr)
    if tid in ('slim', 'harmony'):
        title = S('Lymphatic Slimming or Lymphatic Harmony?', 'Lymphatic Slimming ou Lymphatic Harmony ?')
        intro = S('Both treatments stimulate lymphatic circulation and can ease feelings of swelling and heaviness. The main difference is the technique.',
                  'Ces deux soins stimulent la circulation lymphatique et peuvent atténuer les sensations de gonflement et de lourdeur. La principale différence réside dans la technique.')
        harmony = ('<h3><a href="%s">Lymphatic Harmony</a></h3><p>%s</p>' % (
            P('harmony', lang),
            S('Powder, with soft, slow and precise movements. A delicate, relaxing approach.',
              'Poudre, avec des mouvements doux, lents et précis. Une approche délicate et relaxante.')))
        slim = ('<h3><a href="%s">Lymphatic Slimming</a></h3><p>%s</p>' % (
            P('slim', lang),
            S('Oil, with more dynamic, rhythmic and sculpting movements, combined with work on the body’s contours.',
              'Huile, avec des mouvements plus dynamiques, rythmés et sculptants, associés à un travail sur les contours du corps.')))
        boxes = (harmony + '|' + slim) if tid == 'harmony' else (slim + '|' + harmony)
    elif tid == 'madero':
        title = S('Madero Therapy or Lymphatic Slimming?', 'Madero Therapy ou Lymphatic Slimming ?')
        intro = S('Madero Therapy builds on our Lymphatic Slimming techniques. Here is how they differ.',
                  'La Madero Therapy s’appuie sur les techniques de notre Lymphatic Slimming. Voici ce qui les distingue.')
        mad = ('<h3><a href="%s">Madero Therapy</a></h3><p>%s</p>' % (
            P('madero', lang),
            S('Adds wooden tools to work on body contours and help improve the appearance of skin texture. 60 minutes for up to two areas, 90 minutes for the full body.',
              'Ajoute des outils en bois pour travailler les contours du corps et aider à améliorer l’aspect de la peau. 60 minutes pour une à deux zones, 90 minutes pour le corps entier.')))
        slim = ('<h3><a href="%s">Lymphatic Slimming</a></h3><p>%s</p>' % (
            P('slim', lang),
            S('A dynamic, rhythmic lymphatic massage combining drainage and modelling techniques, to support circulation and help reduce water retention and bloating.',
              'Un massage lymphatique dynamique et rythmé qui associe drainage et modelage, pour soutenir la circulation et aider à réduire la rétention d’eau et les gonflements.')))
        boxes = mad + '|' + slim
    else:
        return ''
    a, b = boxes.split('|')
    return f'''<section class="page-section tinted" aria-labelledby="compare-title"><div class="inner">
<h2 id="compare-title">{title}</h2><p class="prose">{intro}</p>
<div class="compare"><div>{a}</div><div>{b}</div></div>
</div></section>'''


FAQ_FOR = {
    'slim': ['diff', 'duration', 'freq', 'hurt'],
    'harmony': ['diff', 'duration', 'freq', 'hurt'],
    'madero': ['duration', 'freq', 'hurt', 'prepare'],
    'glute': ['duration', 'hurt', 'prepare', 'payment'],
}


def page_treatment(tid, lang):
    S = (lambda en, fr: en if lang == 'en' else fr)
    T = TITLES[tid]
    price = money(min_price(tid), lang)
    title = T['title'][IDX[lang]]
    desc = T['desc'][IDX[lang]].format(p=price)
    crumbs = [(S('Home', 'Accueil'), P('home', lang)), (S('Treatments', 'Nos soins'), P('treatments', lang)), (treat_name(tid), None)]
    hero = hero_html(lang, crumbs, T['h1'][IDX[lang]], treat_text(tid, lang), wide=True)
    faq = faq_dict(lang)
    qa = [faq[k] for k in FAQ_FOR[tid]]
    care = ''
    if tid == 'harmony':
        care = (f'<section class="page-section" aria-labelledby="care-title"><h2 id="care-title">{S("Recovering from surgery or living with lipedema?", "Après une opération ou avec un lipœdème ?")}</h2>'
                f'{details_html(care_items(lang))}</section>')
    others = ''.join(treatment_card(t, lang, compact=True) for t in ORDER if t != tid)
    pkg = packages_table(tid, lang)
    main = hero + f'''<section class="page-section" aria-labelledby="overview-title">
<div class="detail">
<figure><img src="/assets/{PHOTO[tid]}" width="960" height="960" alt="{e(ALT[tid][IDX[lang]])}" decoding="async"></figure>
<div>
<h2 id="overview-title">{S('At a glance', 'En bref')}</h2>
<div style="margin-top:1.4rem">{facts(tid, lang)}</div>
<div class="price-block">{rates_html(tid, lang)}</div>
<div class="contact-actions"><a href="{e(BOOK)}" target="_blank" rel="noopener" class="button booking">{S('Book Now', 'Réserver')}</a>{wa_link(lang)}</div>
</div>
</div>
</section>
<section class="page-section" aria-labelledby="session-title">
<h2 id="session-title">{S('What to expect', 'Le déroulé de votre séance')}</h2>
<div class="prose">{session_html(tid, lang)}</div>
</section>
{compare_html(tid, lang)}
{care}
<section class="page-section{' tinted' if not (tid == 'harmony') else ''}" aria-labelledby="faq-title">{'<div class="inner">' if tid != 'harmony' else ''}
<h2 id="faq-title">{S('Good to know', 'Bon à savoir')}</h2>
{details_html(qa)}
<p class="fine-print">{S('More answers in our ', 'D’autres réponses dans notre ')}<a class="text-link" href="{P('faq', lang)}">FAQ</a>.</p>
{'</div>' if tid != 'harmony' else ''}</section>
<section class="page-section" aria-labelledby="addons-title">
<h2 id="addons-title">{S('Personalise your session', 'Personnalisez votre séance')}</h2>
<p class="prose">{tr('addonCombine', lang)}</p>
{addons_html(lang, skip_glute=(tid == 'glute'))}
</section>
<section class="page-section tinted" aria-labelledby="pkg-title"><div class="inner">
<h2 id="pkg-title">{S('Packages', 'Forfaits')}</h2>
<p class="prose">{S('Save time on rebooking with a package of 3, 5 or 10 sessions.', 'Réservez à l’avance avec un forfait de 3, 5 ou 10 séances.')}</p>
{pkg}
<p class="fine-print">{S('Total prices in IDR. ', 'Prix totaux en IDR. ')}{wa_link(lang, S('Ask about a package on WhatsApp', 'Demander un forfait sur WhatsApp'))} · <a class="text-link" href="{P('packages', lang)}">{S('All packages', 'Tous les forfaits')}</a></p>
</div></section>
<section class="page-section" aria-labelledby="more-title">
<h2 id="more-title">{S('Other treatments', 'Nos autres soins')}</h2>
<div class="t-grid">{others}</div>
</section>'''
    offers = [{'@type': 'Offer', 'name': f'{m} min', 'price': str(p), 'priceCurrency': 'IDR',
               'url': url(tid, lang)} for m, p in TREAT[tid]['rates']]
    ld = [breadcrumb_ld([(S('Home', 'Accueil'), url('home', lang)), (S('Treatments', 'Nos soins'), url('treatments', lang)), (treat_name(tid), url(tid, lang))]),
          {'@context': 'https://schema.org', '@type': 'Service', 'name': treat_name(tid),
           'serviceType': T['service'][IDX[lang]], 'description': treat_text(tid, lang),
           'url': url(tid, lang), 'provider': {'@id': SITE + '/#business'},
           'areaServed': 'Uluwatu, Bali', 'offers': offers}]
    return page_doc(lang, tid, title, desc, main, ld)


# ----------------------------------------------------------------------------
# Packages
# ----------------------------------------------------------------------------

def page_packages(lang):
    S = (lambda en, fr: en if lang == 'en' else fr)
    title = S('Lymphatic Drainage & Madero Therapy Packages | BODIES', 'Forfaits drainage lymphatique & madérothérapie | BODIES')
    desc = S('Packages of 3, 5 or 10 sessions for Lymphatic Slimming, Lymphatic Harmony, Madero Therapy and Glute Sculpt at BODIES, Uluwatu. Prices in IDR.',
             'Forfaits de 3, 5 ou 10 séances : Lymphatic Slimming, Lymphatic Harmony, Madero Therapy et Glute Sculpt chez BODIES, Uluwatu. Tarifs en IDR.')
    crumbs = [(S('Home', 'Accueil'), P('home', lang)), (S('Packages', 'Nos forfaits'), None)]
    lead = S('Planning several sessions? Choose a treatment and a duration, then a package of 3, 5 or 10 sessions. All prices are totals in IDR.',
             'Vous prévoyez plusieurs séances ? Choisissez un soin et une durée, puis un forfait de 3, 5 ou 10 séances. Tous les prix sont des totaux en IDR.')
    hero = hero_html(lang, crumbs, S('Packages for lymphatic drainage and madero therapy', 'Forfaits de drainage lymphatique et de madérothérapie'), lead, wide=True)
    blocks = ''
    for tid in ORDER:
        blocks += (f'<div class="pkg-block">{packages_table(tid, lang)}'
                   f'<p class="fine-print"><a class="text-link" href="{P(tid, lang)}">{S("About", "En savoir plus sur")} {treat_name(tid)}</a></p></div>')
    main = hero + f'''<section class="page-section" aria-labelledby="pkg-prices">
<h2 id="pkg-prices">{S('Prices by treatment', 'Tarifs par soin')}</h2>
{blocks}
<p class="fine-print">{S('To buy or ask about a package, write to us on WhatsApp.', 'Pour acheter un forfait ou poser une question, écrivez-nous sur WhatsApp.')} {wa_link(lang)}</p>
</section>'''
    ld = [breadcrumb_ld([(S('Home', 'Accueil'), url('home', lang)), (S('Packages', 'Nos forfaits'), url('packages', lang))])]
    return page_doc(lang, 'packages', title, desc, main, ld)


# ----------------------------------------------------------------------------
# FAQ
# ----------------------------------------------------------------------------

def page_faq(lang):
    S = (lambda en, fr: en if lang == 'en' else fr)
    title = S('FAQ: Lymphatic Drainage & Madero Therapy | BODIES Uluwatu', 'FAQ : drainage lymphatique & madérothérapie | BODIES Uluwatu')
    desc = S('Answers on pressure and bruising, 60 vs 90 minutes, how often to come, preparation, payment and cancellations at BODIES in Ungasan, Uluwatu.',
             'Réponses sur la pression, les bleus, 60 ou 90 minutes, la fréquence, la préparation, le paiement et les annulations chez BODIES, Ungasan, Uluwatu.')
    crumbs = [(S('Home', 'Accueil'), P('home', lang)), ('FAQ', None)]
    lead = S('Everything you may want to know about lymphatic drainage and madero therapy at BODIES, in Ungasan, Uluwatu.',
             'Tout ce que vous pouvez souhaiter savoir sur le drainage lymphatique et la madérothérapie chez BODIES, à Ungasan, Uluwatu.')
    hero = hero_html(lang, crumbs, tr('faqTitle', lang), lead)
    items = faq_items(lang)
    main = hero + f'''<section class="page-section" aria-labelledby="faq-list">
<h2 id="faq-list" class="sr-only" style="position:absolute;left:-9999px">{S('Questions and answers', 'Questions et réponses')}</h2>
{details_html([(q, a) for _, q, a in items])}
<p class="fine-print">{S('Can’t find your answer? ', 'Vous ne trouvez pas votre réponse ? ')}{wa_link(lang, S('Message us on WhatsApp', 'Écrivez-nous sur WhatsApp'))}</p>
</section>'''
    plain = lambda h: re.sub(r'\s+', ' ', re.sub(r'<(?!/?(p|br|strong|a)\b)[^>]+>', '', h)).strip()
    ld = [breadcrumb_ld([(S('Home', 'Accueil'), url('home', lang)), ('FAQ', url('faq', lang))]),
          {'@context': 'https://schema.org', '@type': 'FAQPage',
           'mainEntity': [{'@type': 'Question', 'name': re.sub('<[^>]+>', '', q),
                           'acceptedAnswer': {'@type': 'Answer', 'text': plain(a.replace('href="/', f'href="{SITE}/'))}}
                          for _, q, a in items]}]
    return page_doc(lang, 'faq', title, desc, main, ld)


# ----------------------------------------------------------------------------
# Studio
# ----------------------------------------------------------------------------

REVIEWS = [
    ('reviewLetizia', 'Letizia T.', 'reviewMadero', 'Madero Therapy · Google'),
    ('reviewMuhammed', 'Muhammed Afraz R.', None, 'Lymph Slimming · Fresha'),
    ('reviewLucy', None, 'reviewHarmony', None),
    ('reviewYuliya', None, 'reviewLymph', None),
]


def reviews_html(lang):
    """The four review cards, copied from the home page markup (same classes, so same design)."""
    src = (SRC / 'index.original.html').read_text(encoding='utf-8')
    figs = re.findall(r'<figure class="review-card">.*?</figure>', src, re.S)
    out = ''
    for fig in figs:
        if lang == 'fr':
            fig = re.sub(r'(<(\w+)\b[^>]*?\sdata-t="([^"]+)"[^>]*>)(.*?)(</\2>)',
                         lambda m: (m.group(1) + FR[m.group(3)] + m.group(5)) if m.group(3) in FR else m.group(0),
                         fig, flags=re.S)
        fig = re.sub(r'\sdata-t="[^"]*"', '', fig)
        out += fig
    return f'<div class="review-grid static-reviews">{out}</div>'


def page_studio(lang):
    S = (lambda en, fr: en if lang == 'en' else fr)
    title = S('The BODIES Studio in Ungasan, Uluwatu | Reviews', 'Le studio BODIES à Ungasan, Uluwatu | Avis')
    desc = S('A welcome drink, a foot wash and a chat about your pressure before every treatment. Discover the BODIES studio in Ungasan and what guests say.',
             'Une boisson, un bain de pieds et un échange sur la pression avant chaque soin. Découvrez le studio BODIES à Ungasan et les avis de nos clients.')
    crumbs = [(S('Home', 'Accueil'), P('home', lang)), (S('The studio', 'Notre studio'), None)]
    hero = hero_html(lang, crumbs, tr('studioTitle', lang),
                     S('BODIES is a specialised body care studio in Ungasan, Uluwatu. ', 'BODIES est un studio de soins du corps à Ungasan, Uluwatu. ') + tr('studioText', lang))
    d = D['descriptions']

    def dalt(k, fallback):
        v = d.get(k)
        return (v[IDX[lang]] if isinstance(v, list) else v) if v else fallback

    photos = [
        ('studio-front.webp', S('The BODIES studio front in Ungasan with the illuminated BODIES sign', 'La façade du studio BODIES à Ungasan avec l’enseigne lumineuse'), True),
        ('studio-reception-wide.webp', dalt('welcomeStudioAlt', ''), False),
        ('studio-lounge-guests.webp', dalt('welcomeGuestsAlt', ''), False),
        ('studio-foot-bath.webp', dalt('welcomeFootBathAlt', ''), False),
        ('studio-welcome-glasses.webp', dalt('welcomeDrinkAlt', ''), False),
        ('studio-welcome-at-desk.webp', dalt('welcomeDeskAlt', ''), False),
    ]
    import os
    grid = ''
    for fn, alt, wide in photos:
        if not (ROOT / 'assets' / fn).exists() or not alt:
            continue
        cls = ''
        grid += f'<figure{cls}><img src="/assets/{fn}" alt="{e(alt)}" loading="lazy" decoding="async"></figure>'
    principles = f'''<div class="principles static">
<div><h3>{tr('p1', lang)}</h3><p>{tr('p1Text', lang)}</p></div>
<div><h3>{tr('p2', lang)}</h3><p>{tr('p2Text', lang)}</p></div>
<div><h3>{tr('p3', lang)}</h3><p>{tr('p3Text', lang)}</p></div></div>'''
    main = hero + f'''<section class="page-section" aria-labelledby="intro-title">
<h2 id="intro-title">{tr('intro', lang)}</h2>
<p class="prose" style="margin-top:1.4rem">{tr('introText', lang)}</p>
{principles}
<div class="photo-grid">{grid}</div>
</section>
<section class="page-section tinted" id="reviews" aria-labelledby="reviews-title"><div class="inner">
<h2 id="reviews-title">{tr('reviewsTitle', lang)}</h2>
<p class="reviews-rating" style="margin-top:1.2rem;display:flex;flex-wrap:wrap;gap:.6rem 2rem"><a class="text-link" href="{GMAPS}" target="_blank" rel="noopener">{tr('reviewsCount', lang)}</a><a class="text-link" href="{FRESHA_PAGE}" target="_blank" rel="noopener">{tr('freshaCount', lang)}</a></p>
<div style="margin-top:1.6rem">{reviews_html(lang)}</div>
<p class="fine-print">{tr('reviewsNote', lang)}</p>
</div></section>
<section class="page-section" aria-labelledby="treat-title">
<h2 id="treat-title">{S('Our treatments', 'Nos soins')}</h2>
<div class="t-grid">{''.join(treatment_card(t, lang, compact=True) for t in ORDER)}</div>
</section>'''
    ld = [breadcrumb_ld([(S('Home', 'Accueil'), url('home', lang)), (S('The studio', 'Notre studio'), url('studio', lang))])]
    return page_doc(lang, 'studio', title, desc, main, ld)


# ----------------------------------------------------------------------------
# Visit
# ----------------------------------------------------------------------------

def page_visit(lang):
    S = (lambda en, fr: en if lang == 'en' else fr)
    title = S('Visit BODIES: Address, Hours & Booking | Uluwatu', 'Nous trouver : adresse, horaires et réservation | BODIES Uluwatu')
    desc = S('BODIES, Jl. Toya Ning II No.99, Ungasan, Bali. Open Monday to Saturday, 10:00 to 20:00. Directions, WhatsApp and online booking.',
             'BODIES, Jl. Toya Ning II No.99, Ungasan, Bali. Ouvert du lundi au samedi, de 10 h à 20 h. Itinéraire, WhatsApp et réservation en ligne.')
    crumbs = [(S('Home', 'Accueil'), P('home', lang)), (S('Visit us', 'Nous trouver'), None)]
    hero = hero_html(lang, crumbs, S('Visit BODIES in Ungasan, Uluwatu', 'Rendez-nous visite à Ungasan, Uluwatu'),
                     S('Our studio is in Ungasan, in the Uluwatu area of Bali. All treatments take place at the studio.',
                       'Notre studio se trouve à Ungasan, dans le secteur d’Uluwatu à Bali. Tous les soins ont lieu au studio.'), actions=False)
    faq = faq_dict(lang)
    main = hero + f'''<section class="page-section" aria-labelledby="where-title">
<h2 id="where-title">{S('Address and opening hours', 'Adresse et horaires')}</h2>
<div class="contact-list">
<div><h3>{S('Address', 'Adresse')}</h3><p>BODIES - Madero &amp; Massage<br>{ADDRESS}</p></div>
<div><h3>{S('Opening hours', 'Horaires')}</h3><p>{tr('hours', lang)}</p></div>
<div><h3>{S('Contact', 'Contact')}</h3><p><a href="{WA}" target="_blank" rel="noopener">WhatsApp</a> · <a href="{IG}" target="_blank" rel="noopener">Instagram</a> · <a href="{TT}" target="_blank" rel="noopener">TikTok</a></p></div>
</div>
<div class="contact-actions"><a href="{e(BOOK)}" target="_blank" rel="noopener" class="button booking">{S('Book Now', 'Réserver')}</a>
<a class="text-link" href="{GMAPS}" target="_blank" rel="noopener">{tr('directions', lang)}</a>
<a class="text-link" href="{AMAPS}" target="_blank" rel="noopener">{tr('appleDirections', lang)}</a></div>
</section>
<section class="page-section tinted" aria-labelledby="arrive-title"><div class="inner">
<h2 id="arrive-title">{S('Before you arrive', 'Avant votre venue')}</h2>
<div class="prose" style="margin-top:1.4rem">{session_html('slim', lang).split('</p>')[0].replace(' You are offered a refreshing drink afterwards.', '').replace(' Une boisson rafraîchissante vous est proposée ensuite.', '')}</p></div>
<div style="margin-top:1.8rem">{details_html([faq['prepare'], faq['book'], faq['payment'], faq['home']])}</div>
</div></section>'''
    ld = [business_ld(lang),
          breadcrumb_ld([(S('Home', 'Accueil'), url('home', lang)), (S('Visit us', 'Nous trouver'), url('visit', lang))])]
    return page_doc(lang, 'visit', title, desc, main, ld, closing=False)
