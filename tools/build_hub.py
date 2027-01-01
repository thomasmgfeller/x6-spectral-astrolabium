#!/usr/bin/env python3
"""Build static research navigation from the authoritative register; stdlib only.

No research commands are executed. All registered claims and evidence summaries
are rendered verbatim and escaped. --check is a read-only freshness gate.
"""
import argparse
import hashlib
import html
import json
import posixpath
import shlex
from pathlib import Path
from urllib.parse import quote
from build_wiki import outputs as wiki_outputs

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://thomasmgfeller.github.io/x6-spectral-astrolabium/'
REPO = 'https://github.com/thomasmgfeller/x6-spectral-astrolabium'
E = html.escape
QGC_01_DATE = '2026-12-23'
QGC_02_DATE = '2026-12-23'
QGC_03_DATE = '2026-12-23'
QGC_04_DATE = '2026-12-23'
DEC31_DATE = '2026-12-31'
DEC30_DATE = '2026-12-30'
DEC29_DATE = '2026-12-29'
DEC28_DATE = '2026-12-28'
DEC27_DATE = '2026-12-27'
DEC26_DATE = '2026-12-26'
I1_RELAY_SERIES_DATE = '2026-12-25'
I1_HANDOVER_DATE = '2026-12-25'
I1_CARRIER_DATE = '2026-12-25'
I1_RELAY3_DATE = '2026-12-24'
I1_SUM3_DATE = '2026-12-24'
I1_CLOCK3_DATE = '2026-12-24'
I1_GROWTH_DELTA_DATE = '2026-12-23'
I1_SIBLINGS_DATE = '2026-12-23'
I1_REACTIONS_DATE = '2026-12-23'
I1_AUTONOMY_DATE = '2026-12-23'
I1_WEIGHT21_DATE = '2026-12-23'
I1_BALANCE_DATE = '2026-12-22'
I1_CHANNEL_DATE = '2026-12-22'
I1_BOUNDARY_DATE = '2026-12-22'
I1_PRESERVATION_DATE = '2026-12-22'
I1_RETENTION_DATE = '2026-12-22'
I1_DECISION_DATE = '2026-12-22'
I1_TRANSFER_DATE = '2026-12-22'
I1_GROWTH_DATE = '2026-12-22'
I1_END_DATE = '2026-12-22'
I1_PAST_DATE = '2026-12-22'
I1_WEIGHTS_DATE = '2026-12-21'
I1_BRANCH_DATE = '2026-12-21'
I1_CLOCK_DATE = '2026-12-21'
I1_REVIEW_DATE = '2026-12-21'
INTEGRATION_REVIEW_DATE = '2026-12-21'
RESERVE_EXIT_DATE = '2026-12-21'
BROWSER_APPS = {
    'astrolabium': ('app/index.html', 'Astrolabium öffnen →'),
    'lorentz-proper-time': ('app/proper-time.html', 'Eigenzeit-Labor öffnen →'),
    'signal-lab': ('app/signal-lab.html', 'Signal Lab öffnen →'),
    'rax-cqg-benchmark': ('app/rax-cqg-lab.html', 'Causal-Set-Labor öffnen →'),
}
PHOTONICS_NOTEBOOK = 'experiments/photonic-two-qubit/laborbetrieb-v0.1/X6_Photonik_Laborbuch.html'
SETUP_IMAGE = 'experiments/photonic-two-qubit/figures/AI_CONCEPT_NOT_PHOTO.png'
CQG_PATH = 'docs/research/rax/cqg-v0.1/'
CQG_DOCUMENT = 'RAX_CQG_Forschungsarchitektur_v0_1'
CQG_BENCHMARK_PATH = 'docs/research/rax/cqg-benchmark-v0.2.0/'


def rel(source, target):
    return posixpath.relpath(target, posixpath.dirname(source) or '.')


def link(url, label, **attrs):
    extras = ''.join(' ' + k + '="' + E(v, quote=True) + '"' for k, v in attrs.items())
    return '<a href="' + E(url, quote=True) + '"' + extras + '>' + E(label) + '</a>'


def source_url(commit, path):
    return REPO + '/blob/' + quote(commit, safe='') + '/' + quote(path, safe='/')


def canonical(path):
    return BASE + (path[:-10] if path.endswith('index.html') else path)


def p(text):
    return '<p>' + E(text) + '</p>'


def page(path, title, description, body, lang='en', translations=None, script=False, software=False):
    de = lang == 'de'
    style_version = ('?v=' + hashlib.sha256((ROOT / 'assets/hub.css').read_bytes()).hexdigest()[:12]
                     if path in {'index.html', 'de/index.html'} else '')
    home = 'de/index.html' if de else 'index.html'
    guide = 'de/guide.html' if de else 'guide/index.html'
    md = str(Path(path).with_suffix('.md'))
    nav = [(home, 'Übersicht' if de else 'Overview'), (guide, 'Einstieg' if de else 'Start here'),
           ('modules/index.html', 'Module' if de else 'Modules'), ('wiki/de/index.html' if de else 'wiki/en/index.html', 'Wiki')]
    other = 'en' if de else 'de'
    language_target = (translations or {}).get(other, 'index.html' if de else 'de/index.html')
    language = link(rel(path, language_target), 'English' if de else 'Deutsch', hreflang=other)
    alternates = ''.join('<link rel="alternate" hreflang="' + code + '" href="' + canonical(dest) + '">\n'
                         for code, dest in (translations or {}).items())
    structured = {'@context': 'https://schema.org', '@type': 'WebPage', 'name': title,
                  'description': description, 'url': canonical(path), 'inLanguage': lang,
                  'isPartOf': {'@type': 'WebSite', 'name': 'X6 Spectral Astrolabium', 'url': BASE}}
    if path in {'index.html', 'de/index.html'}:
        structured['dateModified'] = DEC31_DATE
    if software:
        structured['about'] = {'@type': 'SoftwareSourceCode', 'name': 'X6 Spectral Astrolabium',
                               'codeRepository': REPO, 'description': description,
                               'author': {'@type': 'Person', 'name': 'Thomas Gfeller'}}
    structured_json = json.dumps(structured, ensure_ascii=False).replace('<', '\\u003c')
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)} | X6 Research Hub</title>
<meta name="description" content="{E(description, quote=True)}">
<link rel="canonical" href="{canonical(path)}">
{alternates}<link rel="alternate" type="text/markdown" href="{rel(path, md)}">
<link rel="describedby" href="{rel(path, 'llms.txt')}" type="text/plain">
<link rel="sitemap" href="{rel(path, 'sitemap.xml')}" type="application/xml">
<meta property="og:type" content="website">
<meta property="og:title" content="{E(title, quote=True)}">
<meta property="og:description" content="{E(description, quote=True)}">
<meta property="og:url" content="{canonical(path)}">
<meta property="og:site_name" content="X6 Spectral Astrolabium">
<meta name="twitter:card" content="summary">
<link rel="stylesheet" href="{rel(path, 'assets/hub.css')}{style_version}">
{('<link rel="stylesheet" href="' + rel(path, 'assets/wiki.css') + '">') if path.startswith('wiki/') else ''}
<script type="application/ld+json">{structured_json}</script>
{('<script src="' + rel(path, 'assets/hub.js') + '" defer></script>') if script else ''}
</head>
<body>
<a class="skip" href="#main">{'Zum Inhalt' if de else 'Skip to content'}</a>
<header><a class="brand" href="{rel(path, home)}">X6 <span>Spectral Astrolabium</span></a>
<nav aria-label="{'Hauptnavigation' if de else 'Main navigation'}">{''.join(link(rel(path, dest), label) for dest, label in nav)}{language}{link(REPO, 'GitHub')}</nav></header>
<main id="main">{body}</main>
<footer><p>Thomas Gfeller · {'Offene Forschung' if de else 'Open research'} · {link(rel(path, 'CITATION.cff'), 'CITATION.cff')} · {link(rel(path, md), 'Markdown')} · {link(rel(path, 'llms.txt'), 'llms.txt')}</p>
<p>{'Eigene Beiträge: Apache-2.0. Drittinhalte und Daten behalten ihre eigenen Bedingungen.' if de else 'Original contributions: Apache-2.0. Third-party works and datasets retain their own terms.'} {link(REPO + '/blob/main/LICENSE_SCOPE.md', 'Lizenzumfang' if de else 'License scope')}.</p>
<p>{'Forschungssoftware und endliche Referenzrechnungen. Keine abgeschlossene physische Gerätequalifikation oder unabhängige externe Begutachtung.' if de else 'Research software and finite reference calculations. No completed physical device qualification or independent external review.'}</p></footer>
</body></html>
'''


def atlas_preview(path, folder, copy):
    plates = [('lab', '01_X6_QGC_01_Labor', 1280, 720),
              ('receiver', '02_QDM_01', 850, 476),
              ('network', '07_QGC_01_Auslese', 850, 531)]
    html = '<div class="qgc-preview" role="group" aria-label="' + E(copy['label']) + '">'
    for key, stem, width, height in plates:
        title, category, alt = map(E, copy[key])
        src = rel(path, folder + 'bilder/' + stem)
        priority = ' fetchpriority="high"' if key == 'lab' else ''
        html += (f'<a href="{src}.png" title="{E(copy["expand"])}">'
                 f'<img src="{src}.webp" width="{width}" height="{height}"{priority} alt="{alt}">'
                 f'<span><strong>{title}</strong><small>{category}</small></span></a>')
    return html + '</div>'


def home(path, data, content, lang):
    t = content[lang]
    guide = 'de/guide.html' if lang == 'de' else 'guide/index.html'
    visual, feature = t['setup_visual'], t['cqg_feature']
    gauge = t['u1_lab']
    gauge_app = 'app/eichfeld/index.html'
    gauge_path = 'research/rax_cqg/eichfeld_u1_v0_1/'
    gauge_report = gauge_path + 'X6_Eichfeld_U1_Blindtest.pdf'
    gauge_archive = gauge_path + 'X6_Eichfeld_U1_Pruefpaket.zip'
    dust = t['dust_collapse']
    dust_app = 'app/staubball/index.html?lang=' + lang
    dust_path = 'research/rax_cqg/dust_collapse/'
    qgc4 = t['qgc04']
    qgc4_base = dust_path + 'x6_qgc_04_v0_1/'
    qgc4_time = '<time datetime="' + QGC_04_DATE + '">' + E(qgc4['date']) + '</time>'
    qgc4_links = [(qgc4_base + 'index.html', qgc4['study']),
                  (qgc4_base + 'pruefung/X6_QGC_04.html#s10', qgc4['view']),
                  (qgc4_base + 'pruefung/X6_QGC_04_Stellprobe.pdf', qgc4['template']),
                  (qgc4_base + 'pruefung/X6_QGC_04.pdf', qgc4['pdf']),
                  (qgc4_base + 'X6_QGC_04.zip', qgc4['zip'])]
    qgc3 = t['qgc03']
    qgc3_base = dust_path + 'x6_qgc_03_v0_1/'
    qgc3_time = '<time datetime="' + QGC_03_DATE + '">' + E(qgc3['date']) + '</time>'
    qgc3_links = [(qgc3_base + 'index.html', qgc3['study']),
                  (qgc3_base + 'pruefung/X6_QGC_03.html#s6', qgc3['view']),
                  (qgc3_base + 'pruefung/X6_QGC_03.html#s10', qgc3['loss']),
                  (qgc3_base + 'pruefung/X6_QGC_03.pdf', qgc3['pdf']),
                  (qgc3_base + 'X6_QGC_03.zip', qgc3['zip'])]
    qgc2 = t['qgc02']
    qgc2_base = dust_path + 'x6_qgc_02_v0_1/'
    qgc2_time = '<time datetime="' + QGC_02_DATE + '">' + E(qgc2['date']) + '</time>'
    qgc2_links = [(qgc2_base + 'index.html', qgc2['study']),
                  (qgc2_base + 'pruefung/X6_QGC_02.html#weg', qgc2['view']),
                  (qgc2_base + 'pruefung/X6_QGC_02.pdf', qgc2['pdf']),
                  (qgc2_base + 'X6_QGC_02.zip', qgc2['zip'])]
    qgc = t['qgc01']
    qgc_base = dust_path + 'x6_qgc_01_v0_1/'
    atlas = qgc['atlas']
    atlas_links = [(qgc_base + 'index.html#bildatlas', atlas['show']),
                   (qgc_base + 'X6_QGC_01_Bildatlas.pdf', atlas['pdf']),
                   (qgc_base + 'X6_QGC_01_Visualisierungen.zip', atlas['zip'])]
    qgc_time = '<time datetime="' + QGC_01_DATE + '">' + E(qgc['date']) + '</time>'
    qgc_links = [(qgc_base + 'index.html', qgc['study']),
                 (qgc_base + 'mtp-p0/X6_QGC_01_MTP_P0.html#s5', qgc['view']),
                 (qgc_base + 'mtp-p0/X6_QGC_01_MTP_P0.pdf', qgc['pdf']),
                 (qgc_base + 'X6_QGC_01_MTP_P0.zip', qgc['zip'])]
    inventory = dust.get('inventory')
    relay_cards, relay_notes = [], []
    for step in ('N968', 'N958', 'N948', 'N938', 'N928', 'N918', 'N908', 'N898', 'N888', 'N878', 'N868', 'N858', 'N848', 'N838', 'N828', 'N818', 'N808', 'N798', 'N788', 'N778', 'N768', 'N758', 'N748', 'N738', 'N698', 'N658', 'N618', 'N578', 'N538', 'N498', 'N458', 'N418', 'N378', 'N338', 'N298', 'N258', 'N238', 'N228', 'N218', 'N208', 'N198', 'N188', 'N178', 'N168', 'N158', 'N148', 'N138', 'N128', 'N118', 'N108', 'N98', 'N88', 'N79', 'N72', 'N65', 'N60', 'N55', 'N50', 'N45', 'N40', 'N35', 'N30', 'N24', 'N18', 'N12', None, *range(40, 23, -1)):
        if step == 'N968':
            item = dust['scaleN968']
            folder = dust_path + 'x6_scale_n959_n968_v1_0/'
            heading = 'dust-scale-n968-title'
            report = 'index.html#rechner'
        elif step == 'N958':
            item = dust['scaleN958']
            folder = dust_path + 'x6_scale_n949_n958_v1_0/'
            heading = 'dust-scale-n958-title'
            report = 'index.html#rechner'
        elif step == 'N948':
            item = dust['scaleN948']
            folder = dust_path + 'x6_scale_n939_n948_v1_0/'
            heading = 'dust-scale-n948-title'
            report = 'index.html#rechner'
        elif step == 'N938':
            item = dust['scaleN938']
            folder = dust_path + 'x6_scale_n929_n938_v1_0/'
            heading = 'dust-scale-n938-title'
            report = 'index.html#rechner'
        elif step == 'N928':
            item = dust['scaleN928']
            folder = dust_path + 'x6_scale_n919_n928_v1_0/'
            heading = 'dust-scale-n928-title'
            report = 'index.html#rechner'
        elif step == 'N918':
            item = dust['scaleN918']
            folder = dust_path + 'x6_scale_n909_n918_v1_0/'
            heading = 'dust-scale-n918-title'
            report = 'index.html#rechner'
        elif step == 'N908':
            item = dust['scaleN908']
            folder = dust_path + 'x6_scale_n899_n908_v1_0/'
            heading = 'dust-scale-n908-title'
            report = 'index.html#rechner'
        elif step == 'N898':
            item = dust['scaleN898']
            folder = dust_path + 'x6_scale_n889_n898_v1_0/'
            heading = 'dust-scale-n898-title'
            report = 'index.html#rechner'
        elif step == 'N888':
            item = dust['scaleN888']
            folder = dust_path + 'x6_scale_n879_n888_v1_0/'
            heading = 'dust-scale-n888-title'
            report = 'index.html#rechner'
        elif step == 'N878':
            item = dust['scaleN878']
            folder = dust_path + 'x6_scale_n869_n878_v1_0/'
            heading = 'dust-scale-n878-title'
            report = 'index.html#rechner'
        elif step == 'N868':
            item = dust['scaleN868']
            folder = dust_path + 'x6_scale_n859_n868_v1_0/'
            heading = 'dust-scale-n868-title'
            report = 'index.html#rechner'
        elif step == 'N858':
            item = dust['scaleN858']
            folder = dust_path + 'x6_scale_n849_n858_v1_0/'
            heading = 'dust-scale-n858-title'
            report = 'index.html#rechner'
        elif step == 'N848':
            item = dust['scaleN848']
            folder = dust_path + 'x6_scale_n839_n848_v1_0/'
            heading = 'dust-scale-n848-title'
            report = 'index.html#rechner'
        elif step == 'N838':
            item = dust['scaleN838']
            folder = dust_path + 'x6_scale_n829_n838_v1_0/'
            heading = 'dust-scale-n838-title'
            report = 'index.html#rechner'
        elif step == 'N828':
            item = dust['scaleN828']
            folder = dust_path + 'x6_scale_n819_n828_v1_0/'
            heading = 'dust-scale-n828-title'
            report = 'index.html#rechner'
        elif step == 'N818':
            item = dust['scaleN818']
            folder = dust_path + 'x6_scale_n809_n818_v1_0/'
            heading = 'dust-scale-n818-title'
            report = 'index.html#rechner'
        elif step == 'N808':
            item = dust['scaleN808']
            folder = dust_path + 'x6_scale_n799_n808_v1_0/'
            heading = 'dust-scale-n808-title'
            report = 'index.html#rechner'
        elif step == 'N798':
            item = dust['scaleN798']
            folder = dust_path + 'x6_scale_n789_n798_v1_0/'
            heading = 'dust-scale-n798-title'
            report = 'index.html#rechner'
        elif step == 'N788':
            item = dust['scaleN788']
            folder = dust_path + 'x6_scale_n779_n788_v1_0/'
            heading = 'dust-scale-n788-title'
            report = 'index.html#rechner'
        elif step == 'N778':
            item = dust['scaleN778']
            folder = dust_path + 'x6_scale_n769_n778_v1_0/'
            heading = 'dust-scale-n778-title'
            report = 'index.html#rechner'
        elif step == 'N768':
            item = dust['scaleN768']
            folder = dust_path + 'x6_scale_n759_n768_v1_0/'
            heading = 'dust-scale-n768-title'
            report = 'index.html#rechner'
        elif step == 'N758':
            item = dust['scaleN758']
            folder = dust_path + 'x6_scale_n749_n758_v1_0/'
            heading = 'dust-scale-n758-title'
            report = 'index.html#rechner'
        elif step == 'N748':
            item = dust['scaleN748']
            folder = dust_path + 'x6_scale_n739_n748_v1_0/'
            heading = 'dust-scale-n748-title'
            report = 'index.html#rechner'
        elif step == 'N738':
            item = dust['scaleN738']
            folder = dust_path + 'x6_scale_n699_n738_v1_0/'
            heading = 'dust-scale-n738-title'
            report = 'index.html#rechner'
        elif step == 'N698':
            item = dust['scaleN698']
            folder = dust_path + 'x6_scale_n659_n698_v1_0/'
            heading = 'dust-scale-n698-title'
            report = 'index.html#rechner'
        elif step == 'N658':
            item = dust['scaleN658']
            folder = dust_path + 'x6_scale_n619_n658_v1_0/'
            heading = 'dust-scale-n658-title'
            report = 'index.html#rechner'
        elif step == 'N618':
            item = dust['scaleN618']
            folder = dust_path + 'x6_scale_n579_n618_v1_0/'
            heading = 'dust-scale-n618-title'
            report = 'index.html#rechner'
        elif step == 'N578':
            item = dust['scaleN578']
            folder = dust_path + 'x6_scale_n539_n578_v1_0/'
            heading = 'dust-scale-n578-title'
            report = 'index.html#rechner'
        elif step == 'N538':
            item = dust['scaleN538']
            folder = dust_path + 'x6_scale_n499_n538_v1_0/'
            heading = 'dust-scale-n538-title'
            report = 'index.html#rechner'
        elif step == 'N498':
            item = dust['scaleN498']
            folder = dust_path + 'x6_scale_n459_n498_v1_0/'
            heading = 'dust-scale-n498-title'
            report = 'index.html#rechner'
        elif step == 'N458':
            item = dust['scaleN458']
            folder = dust_path + 'x6_scale_n419_n458_v1_0/'
            heading = 'dust-scale-n458-title'
            report = 'index.html#rechner'
        elif step == 'N418':
            item = dust['scaleN418']
            folder = dust_path + 'x6_scale_n379_n418_v1_0/'
            heading = 'dust-scale-n418-title'
            report = 'index.html#rechner'
        elif step == 'N378':
            item = dust['scaleN378']
            folder = dust_path + 'x6_scale_n339_n378_v1_0/'
            heading = 'dust-scale-n378-title'
            report = 'index.html#rechner'
        elif step == 'N338':
            item = dust['scaleN338']
            folder = dust_path + 'x6_scale_n299_n338_v1_0/'
            heading = 'dust-scale-n338-title'
            report = 'index.html#rechner'
        elif step == 'N298':
            item = dust['scaleN298']
            folder = dust_path + 'x6_scale_n259_n298_v1_0/'
            heading = 'dust-scale-n298-title'
            report = 'index.html#rechner'
        elif step == 'N258':
            item = dust['scaleN258']
            folder = dust_path + 'x6_scale_n239_n258_v1_0/'
            heading = 'dust-scale-n258-title'
            report = 'index.html#rechner'
        elif step == 'N238':
            item = dust['scaleN238']
            folder = dust_path + 'x6_scale_n229_n238_v1_0/'
            heading = 'dust-scale-n238-title'
            report = 'index.html#rechner'
        elif step == 'N228':
            item = dust['scaleN228']
            folder = dust_path + 'x6_scale_n219_n228_v1_0/'
            heading = 'dust-scale-n228-title'
            report = 'index.html#rechner'
        elif step == 'N218':
            item = dust['scaleN218']
            folder = dust_path + 'x6_scale_n209_n218_v1_0/'
            heading = 'dust-scale-n218-title'
            report = 'index.html#rechner'
        elif step == 'N208':
            item = dust['scaleN208']
            folder = dust_path + 'x6_scale_n199_n208_v1_0/'
            heading = 'dust-scale-n208-title'
            report = 'index.html#rechner'
        elif step == 'N198':
            item = dust['scaleN198']
            folder = dust_path + 'x6_scale_n189_n198_v1_0/'
            heading = 'dust-scale-n198-title'
            report = 'index.html#rechner'
        elif step == 'N188':
            item = dust['scaleN188']
            folder = dust_path + 'x6_scale_n179_n188_v1_0/'
            heading = 'dust-scale-n188-title'
            report = 'index.html#rechner'
        elif step == 'N178':
            item = dust['scaleN178']
            folder = dust_path + 'x6_scale_n169_n178_v1_0/'
            heading = 'dust-scale-n178-title'
            report = 'index.html#rechner'
        elif step == 'N168':
            item = dust['scaleN168']
            folder = dust_path + 'x6_scale_n159_n168_v1_0/'
            heading = 'dust-scale-n168-title'
            report = 'index.html#rechner'
        elif step == 'N158':
            item = dust['scaleN158']
            folder = dust_path + 'x6_scale_n149_n158_v1_0/'
            heading = 'dust-scale-n158-title'
            report = 'index.html#rechner'
        elif step == 'N148':
            item = dust['scaleN148']
            folder = dust_path + 'x6_scale_n139_n148_v1_0/'
            heading = 'dust-scale-n148-title'
            report = 'index.html#rechner'
        elif step == 'N138':
            item = dust['scaleN138']
            folder = dust_path + 'x6_scale_n129_n138_v1_0/'
            heading = 'dust-scale-n138-title'
            report = 'index.html#rechner'
        elif step == 'N128':
            item = dust['scaleN128']
            folder = dust_path + 'x6_scale_n119_n128_v1_0/'
            heading = 'dust-scale-n128-title'
            report = 'index.html#rechner'
        elif step == 'N118':
            item = dust['scaleN118']
            folder = dust_path + 'x6_scale_n109_n118_v1_0/'
            heading = 'dust-scale-n118-title'
            report = 'index.html#rechner'
        elif step == 'N108':
            item = dust['scaleN108']
            folder = dust_path + 'x6_scale_n99_n108_v1_0/'
            heading = 'dust-scale-n108-title'
            report = 'index.html#rechner'
        elif step == 'N98':
            item = dust['scaleN98']
            folder = dust_path + 'x6_scale_n89_n98_v1_0/'
            heading = 'dust-scale-n98-title'
            report = 'index.html#rechner'
        elif step == 'N88':
            item = dust['scaleN88']
            folder = dust_path + 'x6_scale_n80_n88_v1_0/'
            heading = 'dust-scale-n88-title'
            report = 'index.html#rechner'
        elif step == 'N79':
            item = dust['scaleN79']
            folder = dust_path + 'x6_scale_n73_n79_v1_0/'
            heading = 'dust-scale-n79-title'
            report = 'index.html#distanz'
        elif step == 'N72':
            item = dust['scaleN72']
            folder = dust_path + 'x6_scale_n66_n72_v1_0/'
            heading = 'dust-scale-n72-title'
            report = 'index.html#sonde'
        elif step == 'N65':
            item = dust['scaleN65']
            folder = dust_path + 'x6_scale_n61_n65_v1_0/'
            heading = 'dust-scale-n65-title'
            report = 'index.html#karte'
        elif step == 'N60':
            item = dust['scaleN60']
            folder = dust_path + 'x6_scale_n56_n60_v1_0/'
            heading = 'dust-scale-n60-title'
            report = 'index.html#vergleich'
        elif step == 'N55':
            item = dust['scaleN55']
            folder = dust_path + 'x6_scale_n51_n55_v1_0/'
            heading = 'dust-scale-n55-title'
            report = 'index.html#zeit'
        elif step == 'N50':
            item = dust['scaleN50']
            folder = dust_path + 'x6_scale_n46_n50_v1_0/'
            heading = 'dust-scale-n50-title'
            report = 'index.html#probe'
        elif step == 'N45':
            item = dust['scaleN45']
            folder = dust_path + 'x6_scale_n41_n45_v1_0/'
            heading = 'dust-scale-n45-title'
            report = 'index.html#vergleich'
        elif step == 'N40':
            item = dust['scaleN40']
            folder = dust_path + 'x6_scale_n36_n40_v1_0/'
            heading = 'dust-scale-n40-title'
            report = 'index.html#rechner'
        elif step == 'N35':
            item = dust['scaleN35']
            folder = dust_path + 'x6_scale_n31_n35_v1_0/'
            heading = 'dust-scale-n35-title'
            report = 'index.html#rechner'
        elif step == 'N30':
            item = dust['scaleN30']
            folder = dust_path + 'x6_scale_n25_n30_v1_0/'
            heading = 'dust-scale-n30-title'
            report = 'index.html#rechner'
        elif step == 'N24':
            item = dust['scaleN24']
            folder = dust_path + 'x6_scale_n19_n24_v1_0/'
            heading = 'dust-scale-n24-title'
            report = 'index.html#rechner'
        elif step == 'N18':
            item = dust['scaleN18']
            folder = dust_path + 'x6_scale_n13_n18_v1_0/'
            heading = 'dust-scale-n18-title'
            report = 'index.html#rechner'
        elif step == 'N12':
            item = dust['scaleN12']
            folder = dust_path + 'x6_scale_n7_n12_v1_0/'
            heading = 'dust-scale-n12-title'
            report = 'index.html#rechner'
        elif step is None:
            item = dust['scaleN']
            folder = dust_path + 'x6_scale_n1_n6_v1_0/'
            heading = 'dust-scale-n-title'
            report = 'index.html#rechner'
        else:
            item = dust[f'i1Step{step}']
            folder = dust_path + f'x6_scale_i1_{step}_v1_0/'
            heading = f'dust-i1-{step}-title'
            report = f'X6_SCALE_I1_{step}.html#rechner'
        stamp = '<time datetime="' + (DEC31_DATE if step in ('N968', 'N958', 'N948') else DEC30_DATE if step in ('N938', 'N928', 'N918', 'N908', 'N898', 'N888', 'N878', 'N868', 'N858', 'N848', 'N838', 'N828', 'N818') else DEC29_DATE if step in ('N808', 'N798', 'N788', 'N778', 'N768', 'N758', 'N748', 'N738', 'N698', 'N658', 'N618', 'N578', 'N538', 'N498') else DEC28_DATE if step in ('N458', 'N418', 'N378', 'N338', 'N298', 'N258', 'N238', 'N228', 'N218', 'N208', 'N198', 'N188', 'N178', 'N168') else DEC27_DATE if step in ("N65", "N72", "N79", "N88", "N98", "N108", "N118", "N128", "N138", "N148", "N158") else DEC26_DATE if step in ("N30", "N35", "N40", "N45", "N50", "N55", "N60") else I1_RELAY_SERIES_DATE) + '">' + E(item['date']) + '</time>'
        targets = [(folder + 'index.html', item['study']),
                   (folder + report, item['report'])]
        if step == 'N148':
            targets.append((dust_path + 'x6_scale_n148_nachtrag_v1_0/index.html', item['supplement']))
        if not relay_cards:
            latest_relay, latest_time, latest_href = item, stamp, targets[0][0]
        relay_cards.append(
            f'<article class="dust-case" aria-labelledby="{heading}"><p>{stamp}</p>'
            + f'<h3 id="{heading}">' + E(item['title']) + '</h3>'
            + p(item['text']) + '<p><strong>' + E(item['status']) + '</strong></p>'
            + '<div class="feature-links">'
            + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                      for i, (target, label) in enumerate(targets))
            + '</div></article>')
        relay_notes.append(
            '### ' + item['title'] + '\n\n' + item['date'] + '\n\n'
            + item['text'] + '\n\n**' + item['status'] + '**\n\n'
            + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in targets) + '\n')
    i1_handover = dust['i1Handover']
    i1_handover_base = dust_path + 'x6_scale_i1_uebergabe_1_2_v1_0/'
    i1_handover_time = '<time datetime="' + I1_HANDOVER_DATE + '">' + E(i1_handover['date']) + '</time>'
    i1_handover_links = [(i1_handover_base + 'index.html', i1_handover['study']),
                       (i1_handover_base + 'X6_SCALE_I1_23.html#rechner', i1_handover['report'])]
    i1_carrier = dust['i1Carrier']
    i1_carrier_base = dust_path + 'x6_scale_i1_traeger_0_1_v1_0/'
    i1_carrier_time = '<time datetime="' + I1_CARRIER_DATE + '">' + E(i1_carrier['date']) + '</time>'
    i1_carrier_links = [(i1_carrier_base + 'index.html', i1_carrier['study']),
                       (i1_carrier_base + 'X6_SCALE_I1_22.html#rechner', i1_carrier['report'])]
    i1_relay3 = dust['i1Relay3']
    i1_relay3_base = dust_path + 'x6_scale_i1_quelleninformation_0_3_v1_0/'
    i1_relay3_time = '<time datetime="' + I1_RELAY3_DATE + '">' + E(i1_relay3['date']) + '</time>'
    i1_relay3_links = [(i1_relay3_base + 'index.html', i1_relay3['study']),
                       (i1_relay3_base + 'X6_SCALE_I1_21.html#rechner', i1_relay3['report'])]
    i1_sum3 = dust['i1Sum3']
    i1_sum3_base = dust_path + 'x6_scale_i1_ausgangssumme_3_v1_0/'
    i1_sum3_time = '<time datetime="' + I1_SUM3_DATE + '">' + E(i1_sum3['date']) + '</time>'
    i1_sum3_links = [(i1_sum3_base + 'index.html', i1_sum3['study']),
                       (i1_sum3_base + 'X6_SCALE_I1_20.html#rechner', i1_sum3['report'])]
    i1_clock3 = dust['i1Clock3']
    i1_clock3_base = dust_path + 'x6_scale_i1_uhr_3_enduhren_v1_0/'
    i1_clock3_time = '<time datetime="' + I1_CLOCK3_DATE + '">' + E(i1_clock3['date']) + '</time>'
    i1_clock3_links = [(i1_clock3_base + 'index.html', i1_clock3['study']),
                       (i1_clock3_base + 'X6_SCALE_I1_19.html#s4', i1_clock3['report'])]
    i1_growth_delta = dust['i1GrowthDelta']
    i1_growth_delta_base = dust_path + 'x6_scale_i1_wachstum_2_delta_v1_0/'
    i1_growth_delta_time = '<time datetime="' + I1_GROWTH_DELTA_DATE + '">' + E(i1_growth_delta['date']) + '</time>'
    i1_growth_delta_links = [(i1_growth_delta_base + 'index.html', i1_growth_delta['study']),
                            (i1_growth_delta_base + 'X6_SCALE_I1_18.html', i1_growth_delta['report'])]
    i1_siblings = dust['i1Siblings']
    i1_siblings_base = dust_path + 'x6_scale_i1_geschwister_4_5_6_v1_0/'
    i1_siblings_time = '<time datetime="' + I1_SIBLINGS_DATE + '">' + E(i1_siblings['date']) + '</time>'
    i1_siblings_links = [(i1_siblings_base + 'index.html', i1_siblings['study']),
                        (i1_siblings_base + 'X6_SCALE_I1_17.html', i1_siblings['report'])]
    i1_reactions = dust['i1Reactions']
    i1_reactions_base = dust_path + 'x6_scale_i1_reaktionen_6_7_v1_0/'
    i1_reactions_time = '<time datetime="' + I1_REACTIONS_DATE + '">' + E(i1_reactions['date']) + '</time>'
    i1_reactions_links = [(i1_reactions_base + 'index.html', i1_reactions['study']),
                        (i1_reactions_base + 'X6_SCALE_I1_16.html', i1_reactions['report'])]
    i1_autonomy = dust['i1Autonomy']
    i1_autonomy_base = dust_path + 'x6_scale_i1_autonome_gewichte_v1_0/'
    i1_autonomy_time = '<time datetime="' + I1_AUTONOMY_DATE + '">' + E(i1_autonomy['date']) + '</time>'
    i1_autonomy_links = [(i1_autonomy_base + 'index.html', i1_autonomy['study']),
                        (i1_autonomy_base + 'X6_SCALE_I1_15.html', i1_autonomy['report'])]
    i1_weight21 = dust['i1Weight21']
    i1_weight21_base = dust_path + 'x6_scale_i1_gewicht_21_v1_0/'
    i1_weight21_time = '<time datetime="' + I1_WEIGHT21_DATE + '">' + E(i1_weight21['date']) + '</time>'
    i1_weight21_links = [(i1_weight21_base + 'index.html', i1_weight21['study']),
                        (i1_weight21_base + 'X6_SCALE_I1_14.html', i1_weight21['report'])]
    i1_balance = dust['i1Balance']
    i1_balance_base = dust_path + 'x6_scale_i1_schnittbilanzen_v1_0/'
    i1_balance_time = '<time datetime="' + I1_BALANCE_DATE + '">' + E(i1_balance['date']) + '</time>'
    i1_balance_links = [(i1_balance_base + 'index.html', i1_balance['study']),
                        (i1_balance_base + 'X6_SCALE_I1_13.html', i1_balance['report'])]
    i1_channel = dust['i1Channel']
    i1_channel_base = dust_path + 'x6_scale_i1_reaktionskanal_v1_0/'
    i1_channel_time = '<time datetime="' + I1_CHANNEL_DATE + '">' + E(i1_channel['date']) + '</time>'
    i1_channel_links = [(i1_channel_base + 'index.html', i1_channel['study']),
                        (i1_channel_base + 'X6_SCALE_I1_Reaktionskanal.html', i1_channel['report'])]
    i1_boundary = dust['i1Boundary']
    i1_boundary_base = dust_path + 'x6_scale_i1_randdynamik_v1_0/'
    i1_boundary_time = '<time datetime="' + I1_BOUNDARY_DATE + '">' + E(i1_boundary['date']) + '</time>'
    i1_boundary_links = [(i1_boundary_base + 'index.html', i1_boundary['study']),
                        (i1_boundary_base + 'X6_SCALE_I1_Randdynamik.html', i1_boundary['report'])]
    i1_preservation = dust['i1Preservation']
    i1_preservation_base = dust_path + 'x6_scale_i1_kausale_erhaltung_v1_0/'
    i1_preservation_time = '<time datetime="' + I1_PRESERVATION_DATE + '">' + E(i1_preservation['date']) + '</time>'
    i1_preservation_links = [(i1_preservation_base + 'index.html', i1_preservation['study']),
                        (i1_preservation_base + 'X6_SCALE_I1_Kausale_Erhaltung.html', i1_preservation['report'])]
    i1_retention = dust['i1Retention']
    i1_retention_base = dust_path + 'x6_scale_i1_erhaltungsbedingungen_v1_0/'
    i1_retention_time = '<time datetime="' + I1_RETENTION_DATE + '">' + E(i1_retention['date']) + '</time>'
    i1_retention_links = [(i1_retention_base + 'index.html', i1_retention['study']),
                        (i1_retention_base + 'X6_SCALE_I1_Erhaltungsbedingungen.html', i1_retention['report'])]
    i1_decision = dust['i1Decision']
    i1_decision_base = dust_path + 'x6_scale_i1_endentscheidung_v1_0/'
    i1_decision_time = '<time datetime="' + I1_DECISION_DATE + '">' + E(i1_decision['date']) + '</time>'
    i1_decision_links = [(i1_decision_base + 'index.html', i1_decision['study']),
                        (i1_decision_base + 'X6_SCALE_I1_Endentscheidung.html', i1_decision['report'])]
    i1_transfer = dust['i1Transfer']
    i1_transfer_base = dust_path + 'x6_scale_i1_transfer_v1_0/'
    i1_transfer_time = '<time datetime="' + I1_TRANSFER_DATE + '">' + E(i1_transfer['date']) + '</time>'
    i1_transfer_links = [(i1_transfer_base + 'index.html', i1_transfer['study']),
                        (i1_transfer_base + 'X6_SCALE_I1_Transfer.html', i1_transfer['report'])]
    i1_growth = dust['i1Growth']
    i1_growth_base = dust_path + 'x6_scale_i1_wachstumsregel_v1_0/'
    i1_growth_time = '<time datetime="' + I1_GROWTH_DATE + '">' + E(i1_growth['date']) + '</time>'
    i1_growth_links = [(i1_growth_base + 'index.html', i1_growth['study']),
                        (i1_growth_base + 'X6_SCALE_I1_Wachstumsregel.html', i1_growth['report'])]
    i1_end = dust['i1End']
    i1_end_base = dust_path + 'x6_scale_i1_endverknuepfung_v1_0/'
    i1_end_time = '<time datetime="' + I1_END_DATE + '">' + E(i1_end['date']) + '</time>'
    i1_end_links = [(i1_end_base + 'index.html', i1_end['study']),
                     (i1_end_base + 'X6_SCALE_I1_Endverknuepfung.html', i1_end['report'])]
    i1_past = dust['i1Past']
    i1_past_base = dust_path + 'x6_scale_i1_vorbereich_v1_0/'
    i1_past_time = '<time datetime="' + I1_PAST_DATE + '">' + E(i1_past['date']) + '</time>'
    i1_past_links = [(i1_past_base + 'index.html', i1_past['study']),
                     (i1_past_base + 'X6_SCALE_I1_Vorbereich.html', i1_past['report'])]
    i1_weights = dust['i1Weights']
    i1_weights_base = dust_path + 'x6_scale_i1_gewichte_v1_0/'
    i1_weights_time = '<time datetime="' + I1_WEIGHTS_DATE + '">' + E(i1_weights['date']) + '</time>'
    i1_weights_links = [(i1_weights_base + 'index.html', i1_weights['study']),
                        (i1_weights_base + 'X6_SCALE_I1_Gewichte.html', i1_weights['report'])]
    i1_branch = dust['i1Branch']
    i1_branch_base = dust_path + 'x6_scale_i1_anfangsreaktionen_v1_0/'
    i1_branch_time = '<time datetime="' + I1_BRANCH_DATE + '">' + E(i1_branch['date']) + '</time>'
    i1_branch_links = [(i1_branch_base + 'index.html', i1_branch['study']),
                       (i1_branch_base + 'X6_SCALE_I1_Anfangsreaktionen.html', i1_branch['report'])]
    i1_clock = dust['i1Clock']
    i1_clock_base = dust_path + 'x6_scale_i1_materie_uhr_v1_0/'
    i1_clock_time = '<time datetime="' + I1_CLOCK_DATE + '">' + E(i1_clock['date']) + '</time>'
    i1_clock_links = [(i1_clock_base + 'index.html', i1_clock['study']),
                      (i1_clock_base + 'X6_SCALE_I1_Materie_Uhr.html', i1_clock['report'])]
    i1 = dust['i1Review']
    i1_page = dust_path + 'x6_scale_i1_pruefvermerk_v1_0/index.html'
    i1_time = '<time datetime="' + I1_REVIEW_DATE + '">' + E(i1['date']) + '</time>'
    i1_links = [(i1_page, i1['study']), (i1_page + '#fortsetzung', i1['report'])]
    integration = dust['integrationReview']
    integration_page = dust_path + 'x6_scale_integrationspruefung_v1_0/index.html'
    integration_time = '<time datetime="' + INTEGRATION_REVIEW_DATE + '">' + E(integration['date']) + '</time>'
    integration_links = [(integration_page, integration['study']),
                         (integration_page + '#leser', integration['report'])]
    reserve_exit = dust['reserveExit']
    reserve_base = dust_path + 'x6_scale_reserveabfluss_v1_0/'
    reserve_time = '<time datetime="' + RESERVE_EXIT_DATE + '">' + E(reserve_exit['date']) + '</time>'
    reserve_links = [(reserve_base + 'index.html', reserve_exit['study']),
                     (reserve_base + 'X6_SCALE_Reserveabfluss.html#versuch', reserve_exit['report'])]
    scale_s2 = dust['scaleS2']
    scale_s2_base = dust_path + 'x6_scale_s2_v1_0/'
    scale_s2_time = '<time datetime="2026-12-18">' + E(scale_s2['date']) + '</time>'
    scale_s2_links = [(scale_s2_base + 'index.html', scale_s2['study']),
                      (scale_s2_base + 'X6_SCALE_S2_Kopplungen.html', scale_s2['report'])]
    scale_s1 = dust['scaleS1']
    scale_s1_base = dust_path + 'x6_scale_s1_v1_0/'
    scale_s1_time = '<time datetime="2026-12-18">' + E(scale_s1['date']) + '</time>'
    scale_s1_links = [(scale_s1_base + 'index.html', scale_s1['study']),
                      (scale_s1_base + 'X6_SCALE_S1_Wirkung.html', scale_s1['report'])]
    weights = dust['autonomy7']
    weights_base = dust_path + 'p3_autonomie_7_v0_1/'
    weights_time = '<time datetime="2026-12-18">' + E(weights['date']) + '</time>'
    weights_links = [(weights_base + 'index.html', weights['study']),
                      (weights_base + 'X6_Autonomie_7_Gutachten.html', weights['report'])]
    autonomy = dust['autonomy6']
    autonomy_base = dust_path + 'p3_autonomie_6_v0_1/'
    autonomy_time = '<time datetime="2026-12-18">' + E(autonomy['date']) + '</time>'
    autonomy_links = [(autonomy_base + 'index.html', autonomy['study']),
                      (autonomy_base + 'X6_Autonomie_6_Gutachten.html', autonomy['report'])]
    reactions = dust['reactions']
    reaction_base = dust_path + 'p3_anfangsreaktionen_v0_1/'
    reaction_time = '<time datetime="2026-12-18">' + E(reactions['date']) + '</time>'
    reaction_links = [(reaction_base + 'index.html', reactions['study']),
                      (reaction_base + 'X6_Anfangsreaktionen.html', reactions['report'])]
    dust_label = dust['label'] + ' · P3'
    inventory_links = inventory_md = ''
    if inventory:
        report = dust_path + inventory['path']
        target = report + '#inventar'
        inventory_links = (
            '<span>' + E(inventory['title']) + ' · <time datetime="2026-12-11">'
            + E(inventory['date']) + '</time></span>'
            + link(rel(path, report), inventory['report'], **{'class': 'button'})
            + link(rel(path, target), inventory['details'], **{'class': 'feature-link'})
        )
        inventory_md = (
            '**' + inventory['title'] + ' · ' + inventory['date'] + '**\n\n'
            + dust['scope'] + '\n\n'
            + '[' + inventory['report'] + '](' + canonical(report) + ') · '
            + '[' + inventory['details_md'] + '](' + BASE + target + ')\n\n'
        )
    clock = dust['clock']
    clock_base = dust_path + 'p3_uhr_21_v0_1/'
    clock_links = [(clock_base + 'colab/index.html', clock['report']),
                   (clock_base + 'index.html', clock['studies'])]
    dust_current = dust['current']
    dust_current_path = dust_path + 'native_c_rang_y4gleichy5_v0_1/'
    dust_current_report = dust_current_path + 'CST_DUST_Vollstaendiger_C_Rang.html'
    dust_current_links = [
        (rel(path, dust_current_report), dust_current['report']),
        (REPO + '/tree/main/' + dust_current_path, dust_current['study']),
        (REPO + '/blob/main/' + dust_path + 'reports/CST_DUST_Vollstaendiger_C_Rang_Publikation.md', dust_current['publication']),
        (REPO + '/blob/main/' + dust_path + 'packages/CST_DUST_Vollstaendiger_C_Rang_Reproduktion.zip', dust_current['package']),
    ]
    dust_methods = dust_path + 'methods/' + ('staubball-methoden.html' if lang == 'de' else 'dust-ball-methods.html')
    dust_proof = REPO + '/blob/e82b46fd1e33053133456be1708a47a1e685fcd8/' + dust_path + 'reports/CST-DUST-Stationaritaet.md'
    dust_coupling_report = dust_path + 'reports/CST_Staubkopplung_Endliche_Summe.pdf'
    dust_coupling_package = dust_path + 'packages/CST_Staubkopplung_Endliche_Summe_Pruefpaket.zip'
    dust_massflow_report = dust_path + 'reports/CST_Staubtransport_Massenfluss.pdf'
    dust_massflow_package = dust_path + 'packages/CST_Staubtransport_Massenfluss_Pruefpaket.zip'
    dust_path_phase_report = dust_path + 'reports/CST_Staubtransport_Wegphasen.pdf'
    dust_path_phase_package = dust_path + 'packages/CST_Staubtransport_Wegphasen_Pruefpaket.zip'
    dust_endpoint_report = dust_path + 'reports/Kausalordnung_Endzustaende_Pruefbericht.pdf'
    dust_endpoint_package = dust_path + 'packages/Kausalordnung_Endzustaende_Reproduktionspaket.zip'
    dust_recursive_report = dust_path + 'reports/Kausalordnung_Rekursive_Wegteilung.pdf'
    dust_recursive_package = dust_path + 'packages/Kausalordnung_Rekursive_Wegteilung_Pruefpaket.zip'
    dust_waypoint_report = dust_path + 'reports/Kausalordnung_Wegpunkt_Pruefbericht.pdf'
    dust_waypoint_package = dust_path + 'packages/Kausalordnung_Wegpunkt_Reproduktionspaket.zip'
    dust_refinement_report = dust_path + 'reports/CST_Wegphasen_4D_Verfeinerung.pdf'
    dust_refinement_package = dust_path + 'packages/CST_Wegphasen_4D_Verfeinerung_Pruefpaket.zip'
    dust_derivation = dust_path + 'reports/CST_Staubkollaps_Quantendynamik_Herleitung.pdf'
    dust_report = dust_path + 'reports/CST_Staubkollaps_Geglaetteter_Massestrom.pdf'
    dust_package = dust_path + 'packages/CST_Staubkollaps_Geglaetteter_Massestrom_Pruefpaket.zip'
    dust_guide = REPO + '/blob/main/' + dust_path + 'README.md'
    eigenzeit = t['eigenzeit_results']
    stability = t['stability_lab']
    body = ('<section class="hero hero-visual"><div class="hero-copy hero-heading">'
            + '<p class="eyebrow">OPEN RESEARCH · PUBLIC PREVIEW</p><h1>' + E(t['headline']) + '</h1></div>'
            + atlas_preview(path, qgc_base, atlas) + '<div class="hero-copy hero-intro">' + p(t['lead']))
    body += ('<p class="hub-update"><strong>' + latest_time + '</strong> · '
             + link(rel(path, latest_href), latest_relay['brief']) + '</p>')
    body += ('<div class="actions atlas-links">'
             + link(rel(path, atlas_links[0][0]), atlas['show'], **{'class': 'button'})
             + link(rel(path, atlas_links[1][0]), atlas['pdf'], **{'class': 'button secondary'})
             + '</div><p class="atlas-package">'
             + link(BASE + atlas_links[2][0], atlas['zip'], download='') + ' · 22 MB</p></div></section>')
    body += '<div class="actions hub-shortcuts">' + link(rel(path, PHOTONICS_NOTEBOOK), visual['launch'], **{'class': 'button photonics-launch'})
    switch_path = 'research/x6_qed/sw01_sw10_v1_0/index.html'
    body += link(rel(path, switch_path) + ('#de' if lang == 'de' else '#en'),
                 'X6-QED · Pauli-Kanäle im Switch' if lang == 'de' else 'X6-QED · Pauli channels in a switch',
                 **{'class': 'button secondary qed-switch-launch'})
    capture_path = 'research/x6_qed/sw11_sw20_v1_0/index.html'
    body += link(rel(path, capture_path) + ('#de' if lang == 'de' else '#en'),
                 'X6-QED · Versuchserfassung vor Aggregation' if lang == 'de' else 'X6-QED · Recording trials before aggregation',
                 **{'class': 'button secondary qed-capture-launch'})
    witness_path = 'research/x6_qed/sw21_sw30_v1_0/index.html'
    body += link(rel(path, witness_path) + ('#de' if lang == 'de' else '#en'),
                 'X6-QED · Gemeinsame Totzeit' if lang == 'de' else 'X6-QED · Shared dead time',
                 **{'class': 'button secondary qed-witness-launch'})
    counters_path = 'research/x6_qed/sw31_sw40_v1_0/index.html'
    body += link(rel(path, counters_path) + '#' + lang,
                 'X6-QED · Warum zwei Zähler einen zweiten Impuls übersehen' if lang == 'de' else 'X6-QED · Why two counters miss a second pulse',
                 **{'class': 'button secondary qed-counters-launch'})
    minimum_path = 'research/x6_qed/sw41_sw50_v1_0/index.html'
    body += link(rel(path, minimum_path) + '#' + lang,
                 'X6-QED · Der zweite Impuls zwischen zwei Proben' if lang == 'de' else 'X6-QED · The second pulse between samples',
                 **{'class': 'button secondary qed-minimum-launch'})
    width_path = 'research/x6_qed/sw51_sw60_v1_0/index.html'
    body += link(rel(path, width_path) + '#' + lang,
                 'X6-QED · Pulsverlauf und unabhängige Breitenmessung' if lang == 'de' else 'X6-QED · Pulse waveform and independent width measurement',
                 **{'class': 'button secondary qed-width-launch'})
    hold_path = 'research/x6_qed/sw211_sw220_v1_0/index.html'
    hold_label = ('X6-QED · Was garantiert ein offener Schalter?' if lang == 'de'
                  else 'X6-QED · What does an open switch guarantee?')
    body += link(rel(path, hold_path) + '#' + lang, hold_label,
                 **{'class': 'button secondary qed-hold-launch'})
    cell_path = 'research/x6_qed/sw201_sw210_v1_0/index.html'
    cell_label = ('X6-QED · Kann die Zelle ihre Messzeit garantieren?' if lang == 'de'
                  else 'X6-QED · Can the cell guarantee its sampling time?')
    body += link(rel(path, cell_path) + '#' + lang, cell_label,
                 **{'class': 'button secondary qed-cell-launch'})
    filters_path = 'research/x6_qed/sw191_sw200_v1_0/index.html'
    filters_label = ('X6-QED · Wann lässt sich ein Momentanpegel sicher prüfen?' if lang == 'de'
                     else 'X6-QED · When can an instantaneous voltage be verified?')
    body += link(rel(path, filters_path) + '#' + lang, filters_label,
                 **{'class': 'button secondary qed-filters-launch'})
    charge_path = 'research/x6_qed/sw181_sw190_v1_0/index.html'
    charge_label = ('X6-QED · Welche Ladung fliesst beim Speichern eines Bits?' if lang == 'de'
                    else 'X6-QED · How much charge flows when a bit is stored?')
    body += link(rel(path, charge_path) + '#' + lang, charge_label,
                 **{'class': 'button secondary qed-charge-launch'})
    direction_path = 'research/x6_qed/sw171_sw180_v1_0/index.html'
    direction_label = ('X6-QED · Kann die Stromrichtung die Bitübernahme belegen?' if lang == 'de'
                       else 'X6-QED · Can current direction verify bit capture?')
    body += link(rel(path, direction_path) + '#' + lang, direction_label,
                 **{'class': 'button secondary qed-direction-launch'})
    bounds_path = 'research/x6_qed/sw161_sw170_v1_0/index.html'
    bounds_label = ('X6-QED · Lassen sich alle Ströme am Speichereingang begrenzen?' if lang == 'de'
                    else 'X6-QED · Can every current at the storage input be limited?')
    body += link(rel(path, bounds_path) + '#' + lang, bounds_label,
                 **{'class': 'button secondary qed-bounds-launch'})
    protection_path = 'research/x6_qed/sw151_sw160_v1_0/index.html'
    protection_label = ('X6-QED · Lässt sich der Eingang vor Bitfehlern schützen?' if lang == 'de'
                        else 'X6-QED · Can the input be protected against a bit error?')
    body += link(rel(path, protection_path) + '#' + lang, protection_label,
                 **{'class': 'button secondary qed-protection-launch'})
    area_path = 'research/x6_qed/sw141_sw150_v1_0/index.html'
    area_label = ('X6-QED · Hinterlässt ein Bitfehler eine Mindestfläche?' if lang == 'de'
                  else 'X6-QED · Is there a minimum signal area for a bit error?')
    body += link(rel(path, area_path) + '#' + lang, area_label,
                 **{'class': 'button secondary qed-area-launch'})
    veto_path = 'research/x6_qed/sw131_sw140_v1_0/index.html'
    veto_label = ('X6-QED · Drei Messwege für ein unabhängiges Veto' if lang == 'de'
                  else 'X6-QED · Three sensing paths for an independent veto')
    body += link(rel(path, veto_path) + '#' + lang, veto_label,
                 **{'class': 'button secondary qed-veto-launch'})
    observation_path = 'research/x6_qed/sw121_sw130_v1_0/index.html'
    observation_label = ('X6-QED · Beobachtbarkeit der ersten Bitübernahme' if lang == 'de'
                         else 'X6-QED · Observability of the first bit capture')
    body += link(rel(path, observation_path) + '#' + lang, observation_label,
                 **{'class': 'button secondary qed-observation-launch'})
    rails_path = 'research/x6_qed/sw111_sw120_v1_0/index.html'
    rails_label = ('X6-QED · Zweischienenspeicher und Übernahmebeleg' if lang == 'de'
                   else 'X6-QED · Dual-rail capture and acknowledgement')
    body += link(rel(path, rails_path) + '#' + lang, rails_label,
                 **{'class': 'button secondary qed-rails-launch'})
    input_path = 'research/x6_qed/sw101_sw110_v1_0/index.html'
    input_label = ('X6-QED · Überwachung am Speichereingang' if lang == 'de'
                   else 'X6-QED · Monitoring the register input')
    body += link(rel(path, input_path) + '#' + lang, input_label,
                 **{'class': 'button secondary qed-input-launch'})
    window_path = 'research/x6_qed/sw91_sw100_v1_0/index.html'
    window_label = ('X6-QED · Flankenfenster und Bilanz SW01–SW100' if lang == 'de'
                    else 'X6-QED · Edge window and review SW01–SW100')
    body += link(rel(path, window_path) + '#' + lang, window_label,
                 **{'class': 'button secondary qed-window-launch'})
    registers_path = 'research/x6_qed/sw81_sw90_v1_0/index.html'
    body += link(rel(path, registers_path) + '#' + lang,
                 'X6-QED · Zwei Register am Komparator' if lang == 'de' else 'X6-QED · Two registers at the comparator',
                 **{'class': 'button secondary qed-registers-launch'})
    timing_path = 'research/x6_qed/sw71_sw80_v1_0/index.html'
    body += link(rel(path, timing_path) + '#' + lang,
                 'X6-QED · Zeitfehler und verlorene Proben' if lang == 'de' else 'X6-QED · Timing errors and lost samples',
                 **{'class': 'button secondary qed-timing-launch'})
    third_path = 'research/x6_qed/sw61_sw70_v1_0/index.html'
    body += link(rel(path, third_path) + '#' + lang,
                 'X6-QED · Der dritte Messweg bei gemeinsamem Ausfall' if lang == 'de' else 'X6-QED · A third measurement path for joint failures',
                 **{'class': 'button secondary qed-third-launch'})
    body += link('#cst-dust-collapse', dust['jump'], **{'class': 'button secondary'})
    body += link(rel(path, 'app/causal-lab/ns21-30/index.html'),
                 'Causal Lab · Mehrkanalprüfung' if lang == 'de' else 'Causal Lab · Compare sensors (DE)',
                 **{'class': 'button ns30-launch'})
    body += link(rel(path, 'app/causal-lab/ns11-20/index.html'),
                 'Causal Lab · Messreihe & Prüfplan' if lang == 'de' else 'Causal Lab · Data & test planner (DE)',
                 **{'class': 'button ns20-launch'})
    body += link(rel(path, 'app/causal-lab/index.html'),
                 'X6 Causal Lab · Signale & Brücken' if lang == 'de' else 'X6 Causal Lab · Signals & bridges (DE)',
                 **{'class': 'button ns-lab-launch'})
    body += link(rel(path, 'app/causal-stability/index.html'), stability['launch'], **{'class': 'button stability-launch'}) + link(rel(path, dust_app), dust['launch'], **{'class': 'button dust-launch'}) + link(rel(path, gauge_app), gauge['launch'], **{'class': 'button gauge-launch'}) + link(rel(path, 'app/index.html'), t['launch_astrolabium'], **{'class': 'button'}) + link(rel(path, 'app/signal-lab.html'), t['launch'], **{'class': 'button secondary'}) + link(rel(path, 'app/proper-time.html'), t['launch_proper_time'], **{'class': 'button'}) + link(rel(path, 'modules/index.html'), t['browse'], **{'class': 'button secondary'}) + link(rel(path, 'wiki/' + lang + '/index.html'), 'X6 verständlich erklärt →' if lang == 'de' else 'X6 explained simply →', **{'class': 'button secondary'}) + link('#eigenzeit-results', eigenzeit['jump'], **{'class': 'button secondary'}) + '</div>'
    eigenzeit_links = [(rel(path, item['path']) if 'path' in item else item['url'], item['label'])
                       for item in eigenzeit['links']]
    for number, study, published, study_links in (
            ('04', qgc4, qgc4_time, qgc4_links),
            ('03', qgc3, qgc3_time, qgc3_links),
            ('02', qgc2, qgc2_time, qgc2_links),
            ('01', qgc, qgc_time, qgc_links)):
        title_id = 'qgc-' + number + '-title'
        body += ('<section class="research-feature" id="x6-qgc-' + number + '" aria-labelledby="' + title_id + '">'
                 + '<div><p class="eyebrow">' + E(study['label']) + ' · ' + published + '</p>'
                 + '<h2 id="' + title_id + '">' + E(study['title']) + '</h2>'
                 + '<p class="feature-intro">' + E(study['text']) + '</p>'
                 + '<p class="feature-status">' + E(study['status']) + '</p></div><div class="feature-links">'
                 + ''.join(link(rel(path, target), label, **{'class': 'button' if i == 0 else 'feature-link'})
                           for i, (target, label) in enumerate(study_links)) + '</div></section>')
    body += '<figure class="setup-visual"><a href="' + rel(path, SETUP_IMAGE) + '" aria-label="' + E(visual['expand'], quote=True) + '"><img src="' + rel(path, SETUP_IMAGE) + '" width="1536" height="1024" loading="lazy" alt="' + E(visual['alt'], quote=True) + '"></a><figcaption><span class="eyebrow">' + E(visual['label']) + '</span><strong>' + E(visual['title']) + '</strong>' + p(visual['caption'])
    body += ('<details class="photonics-sample"><summary>' + E(visual['sample_title']) + '</summary>'
             + p(visual['sample']) + p(visual['replay']) + '</details>')
    body += link(REPO + '/blob/main/experiments/photonic-two-qubit/README.md', visual['details']) + '</figcaption></figure>'
    body += '<section class="research-feature stability-feature" id="causal-stability" aria-labelledby="stability-title"><div><p class="eyebrow">' + E(stability['label']) + '</p><h2 id="stability-title">Causal Stability Lab</h2><p class="feature-intro">' + E(stability['text']) + '</p><p class="feature-status">' + E(stability['scope']) + '</p><div class="feature-links">' + link(rel(path, 'app/causal-stability/index.html'), stability['launch'], **{'class': 'button'}) + link(REPO + '/blob/main/docs/research/cspp/causal-stability-lab/README.md', stability['docs'], **{'class': 'feature-link'}) + '</div></div><a class="stability-preview" href="' + rel(path, 'app/causal-stability/index.html') + '" aria-label="' + E(stability['launch'], quote=True) + '"><img src="' + rel(path, 'assets/causal-stability-preview.png') + '" width="1348" height="926" loading="lazy" alt="' + E(stability['alt'], quote=True) + '"></a></section>'
    body += '<section class="research-feature" id="eigenzeit-results" aria-labelledby="eigenzeit-title"><div><p class="eyebrow">' + E(eigenzeit['date']) + '</p><h2 id="eigenzeit-title">' + E(eigenzeit['title']) + '</h2><p class="feature-intro">' + E(eigenzeit['text']) + '</p><p class="feature-intro">' + E(eigenzeit['status']) + '</p><p class="feature-status">' + E(eigenzeit['previous']) + '</p></div><div class="feature-links">'
    body += ''.join(link(url, label, **{'class': 'button' if i == 0 else 'feature-link'}) for i, (url, label) in enumerate(eigenzeit_links)) + '</div></section>'
    downloads = [(rel(path, 'app/rax-cqg-lab.html'), feature['benchmark']),
                 (rel(path, CQG_BENCHMARK_PATH + 'RAX_CQG_Benchmark_v0_2_0.zip'), feature['package']),
                 (rel(path, 'modules/rax-cqg-benchmark.html'), feature['scope']),
                 (rel(path, CQG_PATH + CQG_DOCUMENT + '.pdf'), feature['pdf']),
                 (REPO + '/blob/main/' + CQG_PATH + 'ARCHITECTURE.md', feature['read']),
                 (rel(path, CQG_PATH + CQG_DOCUMENT + '.docx'), feature['word'])]
    body += '<section class="research-feature" id="rax-cqg" aria-labelledby="cqg-title"><div><p class="eyebrow">' + E(feature['label']) + '</p><h2 id="cqg-title">RAX-CQG</h2><p class="feature-intro">' + E(feature['text']) + '</p><p class="feature-status">' + E(feature['status']) + '</p></div><div class="feature-links">'
    body += ''.join(link(url, label, **{'class': 'button' if i == 0 else 'feature-link'}) for i, (url, label) in enumerate(downloads)) + '</div></section>'
    body += (
        '<section class="research-feature" id="u1-gauge-lab" aria-labelledby="u1-gauge-title">'
        '<div><p class="eyebrow">RAX-CQG · U(1)</p><h2 id="u1-gauge-title">' + E(gauge['title'])
        + '</h2><p class="feature-intro">' + E(gauge['text']) + '</p></div><div class="feature-links">'
        + link(rel(path, gauge_app), gauge['launch'], **{'class': 'button'})
        + link(rel(path, gauge_report), gauge['report'], **{'class': 'feature-link'})
        + link(rel(path, gauge_archive), gauge['archive'], **{'class': 'feature-link'})
        + '</div></section>'
    )
    body += (
        '<section class="research-feature dust-feature" id="cst-dust-collapse" aria-labelledby="dust-collapse-title">'
        '<div><p class="eyebrow">' + E(dust_label) + '</p><h2 id="dust-collapse-title">' + E(dust['title'])
        + '</h2><p class="feature-intro">' + E(dust['text']) + '</p><div class="feature-links">'
        + inventory_links
        + link(rel(path, dust_methods), dust['paper'], **{'class': 'feature-link' if inventory else 'button'})
        + link(dust_proof, dust['proof'], **{'class': 'feature-link'}) + '</div>'
        + '<p class="feature-status">' + E(dust['scope']) + '</p></div>'
        + '<div><div class="dust-cases">' + ''.join(relay_cards)
        + '<article class="dust-case" aria-labelledby="dust-i1-handover-title">'
        + '<p>' + i1_handover_time + '</p><h3 id="dust-i1-handover-title">' + E(i1_handover['title']) + '</h3>'
        + p(i1_handover['text']) + '<p><strong>' + E(i1_handover['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(i1_handover_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-i1-carrier-title">'
        + '<p>' + i1_carrier_time + '</p><h3 id="dust-i1-carrier-title">' + E(i1_carrier['title']) + '</h3>'
        + p(i1_carrier['text']) + '<p><strong>' + E(i1_carrier['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(i1_carrier_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-i1-relay3-title">'
        + '<p>' + i1_relay3_time + '</p><h3 id="dust-i1-relay3-title">' + E(i1_relay3['title']) + '</h3>'
        + p(i1_relay3['text']) + '<p><strong>' + E(i1_relay3['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(i1_relay3_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-i1-sum3-title">'
        + '<p>' + i1_sum3_time + '</p><h3 id="dust-i1-sum3-title">' + E(i1_sum3['title']) + '</h3>'
        + p(i1_sum3['text']) + '<p><strong>' + E(i1_sum3['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(i1_sum3_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-i1-clock3-title">'
        + '<p>' + i1_clock3_time + '</p><h3 id="dust-i1-clock3-title">' + E(i1_clock3['title']) + '</h3>'
        + p(i1_clock3['text']) + '<p><strong>' + E(i1_clock3['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(i1_clock3_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-i1-growth-delta-title">'
        + '<p>' + i1_growth_delta_time + '</p><h3 id="dust-i1-growth-delta-title">' + E(i1_growth_delta['title']) + '</h3>'
        + p(i1_growth_delta['text']) + '<p><strong>' + E(i1_growth_delta['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(i1_growth_delta_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-i1-siblings-title">'
        + '<p>' + i1_siblings_time + '</p><h3 id="dust-i1-siblings-title">' + E(i1_siblings['title']) + '</h3>'
        + p(i1_siblings['text']) + '<p><strong>' + E(i1_siblings['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(i1_siblings_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-i1-reactions-title">'
        + '<p>' + i1_reactions_time + '</p><h3 id="dust-i1-reactions-title">' + E(i1_reactions['title']) + '</h3>'
        + p(i1_reactions['text']) + '<p><strong>' + E(i1_reactions['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(i1_reactions_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-i1-autonomy-title">'
        + '<p>' + i1_autonomy_time + '</p><h3 id="dust-i1-autonomy-title">' + E(i1_autonomy['title']) + '</h3>'
        + p(i1_autonomy['text']) + '<p><strong>' + E(i1_autonomy['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(i1_autonomy_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-i1-weight21-title">'
        + '<p>' + i1_weight21_time + '</p><h3 id="dust-i1-weight21-title">' + E(i1_weight21['title']) + '</h3>'
        + p(i1_weight21['text']) + '<p><strong>' + E(i1_weight21['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(i1_weight21_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-i1-balance-title">'
        + '<p>' + i1_balance_time + '</p><h3 id="dust-i1-balance-title">' + E(i1_balance['title']) + '</h3>'
        + p(i1_balance['text']) + '<p><strong>' + E(i1_balance['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(i1_balance_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-i1-channel-title">'
        + '<p>' + i1_channel_time + '</p><h3 id="dust-i1-channel-title">' + E(i1_channel['title']) + '</h3>'
        + p(i1_channel['text']) + '<p><strong>' + E(i1_channel['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(i1_channel_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-i1-boundary-title">'
        + '<p>' + i1_boundary_time + '</p><h3 id="dust-i1-boundary-title">' + E(i1_boundary['title']) + '</h3>'
        + p(i1_boundary['text']) + '<p><strong>' + E(i1_boundary['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(i1_boundary_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-i1-preservation-title">'
        + '<p>' + i1_preservation_time + '</p><h3 id="dust-i1-preservation-title">' + E(i1_preservation['title']) + '</h3>'
        + p(i1_preservation['text']) + '<p><strong>' + E(i1_preservation['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(i1_preservation_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-i1-retention-title">'
        + '<p>' + i1_retention_time + '</p><h3 id="dust-i1-retention-title">' + E(i1_retention['title']) + '</h3>'
        + p(i1_retention['text']) + '<p><strong>' + E(i1_retention['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(i1_retention_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-i1-decision-title">'
        + '<p>' + i1_decision_time + '</p><h3 id="dust-i1-decision-title">' + E(i1_decision['title']) + '</h3>'
        + p(i1_decision['text']) + '<p><strong>' + E(i1_decision['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(i1_decision_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-i1-transfer-title">'
        + '<p>' + i1_transfer_time + '</p><h3 id="dust-i1-transfer-title">' + E(i1_transfer['title']) + '</h3>'
        + p(i1_transfer['text']) + '<p><strong>' + E(i1_transfer['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(i1_transfer_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-i1-growth-title">'
        + '<p>' + i1_growth_time + '</p><h3 id="dust-i1-growth-title">' + E(i1_growth['title']) + '</h3>'
        + p(i1_growth['text']) + '<p><strong>' + E(i1_growth['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(i1_growth_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-i1-end-title">'
        + '<p>' + i1_end_time + '</p><h3 id="dust-i1-end-title">' + E(i1_end['title']) + '</h3>'
        + p(i1_end['text']) + '<p><strong>' + E(i1_end['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(i1_end_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-i1-past-title">'
        + '<p>' + i1_past_time + '</p><h3 id="dust-i1-past-title">' + E(i1_past['title']) + '</h3>'
        + p(i1_past['text']) + '<p><strong>' + E(i1_past['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(i1_past_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-i1-weights-title">'
        + '<p>' + i1_weights_time + '</p><h3 id="dust-i1-weights-title">' + E(i1_weights['title']) + '</h3>'
        + p(i1_weights['text']) + '<p><strong>' + E(i1_weights['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(i1_weights_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-i1-branch-title">'
        + '<p>' + i1_branch_time + '</p><h3 id="dust-i1-branch-title">' + E(i1_branch['title']) + '</h3>'
        + p(i1_branch['text']) + '<p><strong>' + E(i1_branch['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(i1_branch_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-i1-clock-title">'
        + '<p>' + i1_clock_time + '</p><h3 id="dust-i1-clock-title">' + E(i1_clock['title']) + '</h3>'
        + p(i1_clock['text']) + '<p><strong>' + E(i1_clock['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(i1_clock_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-i1-title">'
        + '<p>' + i1_time + '</p><h3 id="dust-i1-title">' + E(i1['title']) + '</h3>'
        + p(i1['text']) + '<p><strong>' + E(i1['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(i1_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-integration-title">'
        + '<p>' + integration_time + '</p><h3 id="dust-integration-title">' + E(integration['title']) + '</h3>'
        + p(integration['text']) + '<p><strong>' + E(integration['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(integration_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-reserve-exit-title">'
        + '<p>' + reserve_time + '</p><h3 id="dust-reserve-exit-title">' + E(reserve_exit['title']) + '</h3>'
        + p(reserve_exit['text']) + '<p><strong>' + E(reserve_exit['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(reserve_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-scale-s2-title">'
        + '<p>' + scale_s2_time + '</p><h3 id="dust-scale-s2-title">' + E(scale_s2['title']) + '</h3>'
        + p(scale_s2['text']) + '<p><strong>' + E(scale_s2['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(scale_s2_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-scale-s1-title">'
        + '<p>' + scale_s1_time + '</p><h3 id="dust-scale-s1-title">' + E(scale_s1['title']) + '</h3>'
        + p(scale_s1['text']) + '<p><strong>' + E(scale_s1['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(scale_s1_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-weights-title">'
        + '<p>' + weights_time + '</p><h3 id="dust-weights-title">' + E(weights['title']) + '</h3>'
        + p(weights['text']) + '<p><strong>' + E(weights['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(weights_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-autonomy-title">'
        + '<p>' + autonomy_time + '</p><h3 id="dust-autonomy-title">' + E(autonomy['title']) + '</h3>'
        + p(autonomy['text']) + '<p><strong>' + E(autonomy['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(autonomy_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-reactions-title">'
        + '<p>' + reaction_time + '</p><h3 id="dust-reactions-title">' + E(reactions['title']) + '</h3>'
        + p(reactions['text']) + '<p><strong>' + E(reactions['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(reaction_links))
        + '</div></article><article class="dust-case" aria-labelledby="dust-clock-title">'
        + '<p><time datetime="2026-12-13">' + E(clock['date']) + '</time></p>'
        + '<h3 id="dust-clock-title">' + E(clock['title']) + '</h3>'
        + p(clock['text']) + '<p><strong>' + E(clock['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(rel(path, target), label, **({'class': 'button'} if i == 0 else {}))
                  for i, (target, label) in enumerate(clock_links))
        + link(rel(path, dust_path + 'p3_uhr_21_gutachten_v0_1/index.html'), reactions['audit'])
        + '</div></article></div><details class="dust-archive dust-rank-archive"><summary>'
        + E(clock['archive']) + '</summary>'
        + '<article class="dust-cases" aria-labelledby="dust-current-title">'
        + '<p><time datetime="2026-12-09">' + E(dust_current['date']) + '</time></p>'
        + '<h3 id="dust-current-title">' + E(dust_current['title']) + '</h3>'
        + p(dust_current['text']) + '<p><strong>' + E(dust_current['status']) + '</strong></p>'
        + '<div class="feature-links">'
        + ''.join(link(url, label, **({'class': 'button'} if i == 0 else {}))
                  for i, (url, label) in enumerate(dust_current_links))
        + '</div></article></details><details class="dust-archive"><summary>' + E(dust['earlier']) + '</summary>'
        + '<figure class="dust-cases"><div class="dust-case"><span class="dust-order" aria-hidden="true">'
        + '<i></i><span>→</span><i class="occupied"></i><span>→</span><i class="occupied"></i></span>'
        + '<h3>' + E(dust['chain']) + '</h3>' + p(dust['chain_result']) + '</div>'
        + '<div class="dust-case"><span class="dust-order" aria-hidden="true">' + '<i></i>' * 5 + '</span>'
        + '<h3>' + E(dust['empty']) + '</h3>' + p(dust['empty_result']) + '</div>'
        + '<figcaption>' + E(dust['figure_key']) + '</figcaption></figure></details></div>'
        + '<div class="dust-lab">' + p(dust['lab_text'])
        + link(rel(path, dust_app), dust['launch'], **{'class': 'feature-link'}) + '</div>'
        + '<details class="dust-archive"><summary>' + E(dust['archive']) + '</summary><div class="feature-links">'
        + link(dust_guide, dust['dossier'], **{'class': 'feature-link'})
        + link(REPO + '/blob/main/' + dust_path + 'weight_robustness_v0_1/README.md', 'Gewichtsrobustheit: positive globale Untergrenze des vollständigen Blocks (DE) →' if lang == 'de' else 'Weight robustness: positive global lower bound for the complete block (DE) →', **{'class': 'feature-link'})
        + link(REPO + '/blob/main/' + dust_path + 'basis_invariant_coupling_v0_1/README.md', 'Basisunabhängiger Kopplungsbefund: vollständiger Block und zertifizierte Singularzahl (DE) →' if lang == 'de' else 'Basis-independent coupling: complete block and certified singular value (DE) →', **{'class': 'feature-link'})
        + link(REPO + '/blob/main/' + dust_path + 'reduction_bound_v0_1/README.md', 'Reduktionsfehler: obere Schranke; kompakte Basis weiterhin HOLD (DE) →' if lang == 'de' else 'Reduction error: upper bound; compact basis remains HOLD (DE) →', **{'class': 'feature-link'})
        + link(REPO + '/blob/main/' + dust_path + 'extended_sewing_v0_1/README.md', 'Erweiterter Randvertrag: 1.089 Verklebungen exakt rekonstruiert (DE) →' if lang == 'de' else 'Extended boundary contract: 1,089 sewings reconstructed exactly (DE) →', **{'class': 'feature-link'})
        + link(REPO + '/blob/main/' + dust_path + 'coupled_kernel_domain_v0_1/README.md', 'Gekoppelter Kern: Gegenbeispiel zur L²-Evolution und kontrollierte Testpaarungen (DE) →' if lang == 'de' else 'Coupled kernel: counterexample to L² evolution and controlled test pairings (DE) →', **{'class': 'feature-link'})
        + link(REPO + '/blob/main/' + dust_path + 'reduction_gluing_v0_1/README.md', 'Zustandsbeschränkung und Verklebung: fehlende Moden und Intervallterme (DE) →' if lang == 'de' else 'State reduction and gluing: missing modes and interval terms (DE) →', **{'class': 'feature-link'})
        + link(REPO + '/blob/main/' + dust_path + 'parity_mixing_v0_1/README.md', 'Paritätserlaubter AA-Mischblock: Nichtnullbefund und Wirkungsvergleich (DE) →' if lang == 'de' else 'Parity-allowed AA mixing: certified nonzero result and action control (DE) →', **{'class': 'feature-link'})
        + link(REPO + '/blob/main/' + dust_path + 'amplitude_existence_v0_1/README.md', 'Endliche AA-Amplitude: Staubintegrale und Abel-Grenzwert abgesichert (DE) →' if lang == 'de' else 'Finite AA amplitude: dust integrability and controlled Abel limit (DE) →', **{'class': 'feature-link'})
        + link(REPO + '/blob/main/' + dust_path + 'boundary_state_space_v0_1/README.md', 'Randzustandsraum A → A: vier normierte Pakete, Gram-Rang geprüft (DE) →' if lang == 'de' else 'A → A boundary state space: four normalized packets, checked Gram rank (DE) →', **{'class': 'feature-link'})
        + link(REPO + '/blob/main/' + dust_path + 'minimal_scalar_action_v0_1/README.md', 'Gemeinsamer Skalarwirkungsansatz: 25 Kontrollen; physikalische Qualifikation offen (DE) →' if lang == 'de' else 'Joint scalar-action candidate: 25 checks; physical qualification open (DE) →', **{'class': 'feature-link'})
        + link(REPO + '/blob/main/' + dust_path + 'directed_boundary_v0_1/README.md', 'Gerichteter Randvertrag und Gaußprojektion: korrigierte Achtzustandsprüfung (DE) →' if lang == 'de' else 'Directed boundary and Gaussian projection: corrected eight-state audit (DE) →', **{'class': 'feature-link'})
        + (''.join(link(REPO + '/blob/main/' + dust_path + target, label, **{'class': 'feature-link'}) for target, label in [
            ('selected_auxiliary_normalization_v0_1/README.md', 'Selected auxiliary basis: corrected normalization; physical boundary space open (DE) →'),
            ('geometry_control_8x8_v0_2/README.md', '8×8 geometry control: corrected basis and reproducible data (DE) →'),
            ('boundary_kernel_benchmark_v0_1/README.md', 'CST-DUST boundary-kernel benchmark: exact controls, physical derivation open (DE) →'),
            ('n0b_2c_mf_v0_2/README.md', 'N0B-2C-MF: corrected reference model; CST derivation open (DE) →'),
        ]) if lang == 'en' else '')
        + link(rel(path, dust_coupling_report), dust['coupling_report'], **{'class': 'feature-link'})
        + link(rel(path, dust_coupling_package), dust['coupling_package'], **{'class': 'feature-link'})
        + link(rel(path, dust_massflow_report), dust['massflow_report'], **{'class': 'feature-link'})
        + link(rel(path, dust_massflow_package), dust['massflow_package'], **{'class': 'feature-link'})
        + link(rel(path, dust_path_phase_report), dust['path_phase_report'], **{'class': 'feature-link'})
        + link(rel(path, dust_path_phase_package), dust['path_phase_package'], **{'class': 'feature-link'})
        + link(rel(path, dust_endpoint_report), dust['endpoint_report'], **{'class': 'feature-link'})
        + link(rel(path, dust_endpoint_package), dust['endpoint_package'], **{'class': 'feature-link'})
        + link(rel(path, dust_recursive_report), dust['recursive_report'], **{'class': 'feature-link'})
        + link(rel(path, dust_recursive_package), dust['recursive_package'], **{'class': 'feature-link'})
        + link(rel(path, dust_waypoint_report), dust['waypoint_report'], **{'class': 'feature-link'})
        + link(rel(path, dust_waypoint_package), dust['waypoint_package'], **{'class': 'feature-link'})
        + link(rel(path, dust_refinement_report), dust['refinement_report'], **{'class': 'feature-link'})
        + link(rel(path, dust_refinement_package), dust['refinement_package'], **{'class': 'feature-link'})
        + link(rel(path, dust_derivation), dust['derivation'], **{'class': 'feature-link'})
        + link(rel(path, dust_report), dust['report'], **{'class': 'feature-link'})
        + link(rel(path, dust_package), dust['package'], **{'class': 'feature-link'}) + '</div></details></section>'
    )
    body += '<section aria-labelledby="tools"><h2 id="tools">' + E(t['tools_title']) + '</h2>' + p(t['tools_intro']) + '<div class="tool-grid">'
    for item in t['tools']:
        body += '<article class="card tool-card"><p class="eyebrow">' + E(item['kind']) + '</p><h3>' + E(item['title']) + '</h3>' + p(item['text']) + link(rel(path, 'modules/' + item['module'] + '.html'), item['button'], **{'class': 'button secondary'}) + '</article>'
    body += '</div></section>'
    body += '<section aria-labelledby="paths"><h2 id="paths">' + E(t['paths_title']) + '</h2><div class="path-grid">'
    for i, card in enumerate(t['paths']):
        body += '<article class="card"><p class="number">0' + str(i + 1) + '</p><h3>' + E(card['title']) + '</h3>' + p(card['text']) + link(rel(path, guide) + '#' + card['id'], card['link']) + '</article>'
    body += '</div></section><section class="split"><div><p class="eyebrow">' + E(t['priority_label']) + '</p><h2>' + E(t['priority_title']) + '</h2>' + p(t['priority_text'])
    body += link(rel(path, 'modules/lorentz-n7-complete.html'), t['priority_link'], **{'class': 'button secondary'}) + '</div><aside class="note"><h2>' + E(t['limits_title']) + '</h2>' + p(t['limits']) + '</aside></section>'
    body += '<section aria-labelledby="topics"><h2 id="topics">' + E(t['topics_title']) + '</h2><ul class="topic-list">'
    for item in t['topics']:
        body += '<li>' + link(rel(path, 'modules/' + item['module'] + '.html'), item['title'], **{'class': 'button secondary'}) + '<span>' + E(item['text']) + '</span></li>'
    body += '</ul></section><section class="note"><h2>' + E(t['status_title']) + '</h2>'
    body += p(t['snapshot'].format(count=len(data['modules']), date=data['snapshot_date']))
    body += '<p>' + link(rel(path, 'docs/MODULE_REGISTRY.md'), t['register']) + ' · ' + link(rel(path, 'MODULE_REGISTRY.json'), 'JSON') + '</p>'
    body += p(t['window']) + '<p><time datetime="' + data['agent_window']['stop_local'] + '">19 October 2026, 00:00 Europe/Zurich</time> · <code>' + data['agent_window']['stop_utc'] + '</code></p></section>'
    md = '# ' + t['headline'] + '\n\n' + t['lead'] + '\n\n'
    md += '**' + latest_relay['date'] + '** · [' + latest_relay['brief'] + '](' + canonical(latest_href) + ')\n\n'
    md += ('**' + atlas['label'] + '** · '
           + ' · '.join('[' + label + '](' + BASE + target + ')' for target, label in atlas_links) + '\n\n')
    switch_label = 'X6-QED · SW05 Modell-PASS, Hardware offen' if lang == 'de' else 'X6-QED · SW05 model pass, hardware open'
    md += '[' + switch_label + '](' + canonical('research/x6_qed/sw01_sw10_v1_0/index.html') + '#' + lang + ')\n\n'
    capture_label = 'X6-QED · SW15 Erfassung im Modell, Hardware HOLD' if lang == 'de' else 'X6-QED · SW15 digital capture, hardware on hold'
    md += '[' + capture_label + '](' + canonical('research/x6_qed/sw11_sw20_v1_0/index.html') + '#' + lang + ')\n\n'
    witness_label = 'X6-QED · SW25 STOP am Doppelabgriff' if lang == 'de' else 'X6-QED · SW25 STOP for dual readout'
    md += '[' + witness_label + '](' + canonical('research/x6_qed/sw21_sw30_v1_0/index.html') + '#' + lang + ')\n\n'
    counters_label = 'X6-QED · SW35 STOP für die beiden Flankenzähler' if lang == 'de' else 'X6-QED · SW35 STOP for the two edge counters'
    md += '[' + counters_label + '](' + canonical('research/x6_qed/sw31_sw40_v1_0/index.html') + '#' + lang + ')\n\n'
    minimum_label = 'X6-QED · SW45 STOP für den Minimumspeicher' if lang == 'de' else 'X6-QED · SW45 STOP for the minimum detector'
    md += '[' + minimum_label + '](' + canonical('research/x6_qed/sw41_sw50_v1_0/index.html') + '#' + lang + ')\n\n'
    width_label = 'X6-QED · SW55 PASS im Modell, Hardware HOLD' if lang == 'de' else 'X6-QED · SW55 PASS in the model, hardware on hold'
    md += '[' + width_label + '](' + canonical('research/x6_qed/sw51_sw60_v1_0/index.html') + '#' + lang + ')\n\n'
    md += '[' + hold_label + '](' + canonical(hold_path) + '#' + lang + ')\n\n'
    md += '[' + cell_label + '](' + canonical(cell_path) + '#' + lang + ')\n\n'
    md += '[' + filters_label + '](' + canonical(filters_path) + '#' + lang + ')\n\n'
    md += '[' + charge_label + '](' + canonical(charge_path) + '#' + lang + ')\n\n'
    md += '[' + direction_label + '](' + canonical(direction_path) + '#' + lang + ')\n\n'
    md += '[' + bounds_label + '](' + canonical(bounds_path) + '#' + lang + ')\n\n'
    md += '[' + protection_label + '](' + canonical(protection_path) + '#' + lang + ')\n\n'
    md += '[' + area_label + '](' + canonical(area_path) + '#' + lang + ')\n\n'
    md += '[' + veto_label + '](' + canonical(veto_path) + '#' + lang + ')\n\n'
    md += '[' + observation_label + '](' + canonical(observation_path) + '#' + lang + ')\n\n'
    md += '[' + rails_label + '](' + canonical(rails_path) + '#' + lang + ')\n\n'
    md += '[' + input_label + '](' + canonical(input_path) + '#' + lang + ')\n\n'
    md += '[' + window_label + '](' + canonical(window_path) + '#' + lang + ')\n\n'
    registers_label = 'X6-QED · SW81–SW90 · Zwei Register am Komparator' if lang == 'de' else 'X6-QED · SW81–SW90 · Two registers at the comparator'
    md += '[' + registers_label + '](' + canonical('research/x6_qed/sw81_sw90_v1_0/index.html') + '#' + lang + ')\n\n'
    timing_label = 'X6-QED · SW75 STOP für Takt und Erfassung' if lang == 'de' else 'X6-QED · SW75 STOP for timing and capture'
    md += '[' + timing_label + '](' + canonical('research/x6_qed/sw71_sw80_v1_0/index.html') + '#' + lang + ')\n\n'
    third_label = 'X6-QED · SW65 PASS im Modell, Hardware HOLD' if lang == 'de' else 'X6-QED · SW65 PASS in the model, hardware on hold'
    md += '[' + third_label + '](' + canonical('research/x6_qed/sw61_sw70_v1_0/index.html') + '#' + lang + ')\n\n'
    md += '[' + visual['launch'] + '](' + canonical(PHOTONICS_NOTEBOOK) + ')\n\n'
    md += '[' + ('Wiki: X6 verständlich erklärt' if lang == 'de' else 'Wiki: X6 explained simply') + '](' + canonical('wiki/' + lang + '/index.html') + ')\n\n'
    md += '## X6 Causal Lab · NS21–NS30\n\n'
    md += ('Messkanäle vergleichen, Sensor und Leitung im Modell unterscheiden und bei wechselndem Rauschen zwei Detektoren prüfen. Im verdeckten Versuch wurden zwei von sechs Kriterien erfüllt. Nur explorativ.'
           if lang == 'de' else 'Compare synchronized channels and two noise models. The adaptive candidate met two of six criteria in the internally concealed test. Exploratory only.')
    md += '\n\n[' + ('Mehrkanalprüfung öffnen' if lang == 'de' else 'Open comparison (German)') + '](' + canonical('app/causal-lab/ns21-30/index.html') + ')\n\n'
    md += '## X6 Causal Lab · NS11–NS20\n\n'
    md += ('Bei korreliertem Rauschen Impulse und Pegeländerungen suchen, einen Prüfplan erstellen und zwei Hanford-Testsignale nachrechnen. Alle 22 realen Referenzen liegen ausserhalb des allgemeinen Detektormodells. Nur explorativ.'
           if lang == 'de' else 'Screen correlated series for impulses and shifts, plan the next comparison and replay two known Hanford injections. All 22 real reference blocks failed the general detector checks. Exploratory only.')
    md += '\n\n[' + ('Messreihe und Prüfplan öffnen' if lang == 'de' else 'Open test planner (German)') + '](' + canonical('app/causal-lab/ns11-20/index.html') + ')\n\n'
    md += '## X6 Causal Lab · NS1–NS10\n\n'
    md += ('Starke Impulse und schwache Signaländerungen in lokalen Messreihen suchen. Im Brückenmodell lassen sich Rückfragen und Eingriffe prüfen. Nur zur explorativen Sichtung.'
           if lang == 'de' else 'Screen local series for impulses and subtle shifts. Explore questions and interventions on a four-stem network. Exploratory use only.')
    md += '\n\n[' + ('Labor öffnen' if lang == 'de' else 'Open lab (German)') + '](' + canonical('app/causal-lab/index.html') + ')\n\n'
    md += '## Causal Stability Lab\n\n' + stability['text'] + '\n\n' + stability['scope'] + '\n\n[' + stability['launch'] + '](' + canonical('app/causal-stability/index.html') + ') · [' + stability['docs'] + '](' + REPO + '/blob/main/docs/research/cspp/causal-stability-lab/README.md)\n\n'
    for target, label in [('app/index.html', t['launch_astrolabium']), ('app/signal-lab.html', t['launch']), ('app/proper-time.html', t['launch_proper_time']), ('modules/index.html', t['browse'])]:
        md += '- [' + label + '](' + canonical(target) + ')\n'
    md += '\n## ' + eigenzeit['title'] + '\n\n' + eigenzeit['date'] + '\n\n' + eigenzeit['text'] + '\n\n' + eigenzeit['status'] + '\n\n' + eigenzeit['previous'] + '\n\n' + ''.join('- [' + item['label'] + '](' + (BASE + item['path'] if 'path' in item else item['url']) + ')\n' for item in eigenzeit['links'])
    md += '\n## ' + visual['title'] + '\n\n![' + visual['alt'] + '](' + BASE + SETUP_IMAGE + ')\n\n' + visual['caption'] + '\n\n' + visual['sample'] + '\n\n' + visual['replay'] + '\n\n[' + visual['details'] + '](' + REPO + '/blob/main/experiments/photonic-two-qubit/README.md)\n'
    for study, study_links in ((qgc4, qgc4_links), (qgc3, qgc3_links), (qgc2, qgc2_links), (qgc, qgc_links)):
        md += ('\n### ' + study['label'] + ' · ' + study['title'] + '\n\n' + study['text'] + '\n\n**'
               + study['status'] + '**\n\n' + ''.join('- [' + label + '](' + BASE + target + ')\n'
                                                     for target, label in study_links))
    md += '\n## RAX-CQG · ' + feature['label'] + '\n\n' + feature['text'] + '\n\n' + feature['status'] + '\n\n'
    for target, label in [(BASE + 'app/rax-cqg-lab.html', feature['benchmark']), (BASE + CQG_BENCHMARK_PATH + 'RAX_CQG_Benchmark_v0_2_0.zip', feature['package']), (BASE + 'modules/rax-cqg-benchmark.html', feature['scope']), (BASE + CQG_PATH + CQG_DOCUMENT + '.pdf', feature['pdf']), (REPO + '/blob/main/' + CQG_PATH + 'ARCHITECTURE.md', feature['read']), (BASE + CQG_PATH + CQG_DOCUMENT + '.docx', feature['word'])]:
        md += '- [' + label + '](' + target + ')\n'
    md += ('\n## ' + gauge['title'] + '\n\n' + gauge['text'] + '\n\n'
           + '[' + gauge['launch'] + '](' + BASE + gauge_app + ') · '
           + '[' + gauge['report'] + '](' + BASE + gauge_report + ') · '
           + '[' + gauge['archive'] + '](' + BASE + gauge_archive + ')\n')
    md += ('\n## ' + dust['label'] + ' · ' + dust['title'] + '\n\n' + dust['text'] + '\n\n'
           + ''.join(relay_notes)
           + '### ' + i1_handover['title'] + '\n\n' + i1_handover['date'] + '\n\n'
           + i1_handover['text'] + '\n\n**' + i1_handover['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in i1_handover_links) + '\n'
           + '### ' + i1_carrier['title'] + '\n\n' + i1_carrier['date'] + '\n\n'
           + i1_carrier['text'] + '\n\n**' + i1_carrier['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in i1_carrier_links) + '\n'
           + '### ' + i1_relay3['title'] + '\n\n' + i1_relay3['date'] + '\n\n'
           + i1_relay3['text'] + '\n\n**' + i1_relay3['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in i1_relay3_links) + '\n'
           + '### ' + i1_sum3['title'] + '\n\n' + i1_sum3['date'] + '\n\n'
           + i1_sum3['text'] + '\n\n**' + i1_sum3['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in i1_sum3_links) + '\n'
           + '### ' + i1_clock3['title'] + '\n\n' + i1_clock3['date'] + '\n\n'
           + i1_clock3['text'] + '\n\n**' + i1_clock3['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in i1_clock3_links) + '\n'
           + '### ' + i1_growth_delta['title'] + '\n\n' + i1_growth_delta['date'] + '\n\n'
           + i1_growth_delta['text'] + '\n\n**' + i1_growth_delta['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in i1_growth_delta_links) + '\n'
           + '### ' + i1_siblings['title'] + '\n\n' + i1_siblings['date'] + '\n\n'
           + i1_siblings['text'] + '\n\n**' + i1_siblings['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in i1_siblings_links) + '\n'
           + '### ' + i1_reactions['title'] + '\n\n' + i1_reactions['date'] + '\n\n'
           + i1_reactions['text'] + '\n\n**' + i1_reactions['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in i1_reactions_links) + '\n'
           + '### ' + i1_autonomy['title'] + '\n\n' + i1_autonomy['date'] + '\n\n'
           + i1_autonomy['text'] + '\n\n**' + i1_autonomy['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in i1_autonomy_links) + '\n'
           + '### ' + i1_weight21['title'] + '\n\n' + i1_weight21['date'] + '\n\n'
           + i1_weight21['text'] + '\n\n**' + i1_weight21['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in i1_weight21_links) + '\n'
           + '### ' + i1_balance['title'] + '\n\n' + i1_balance['date'] + '\n\n'
           + i1_balance['text'] + '\n\n**' + i1_balance['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in i1_balance_links) + '\n'
           + '### ' + i1_channel['title'] + '\n\n' + i1_channel['date'] + '\n\n'
           + i1_channel['text'] + '\n\n**' + i1_channel['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in i1_channel_links) + '\n'
           + '### ' + i1_boundary['title'] + '\n\n' + i1_boundary['date'] + '\n\n'
           + i1_boundary['text'] + '\n\n**' + i1_boundary['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in i1_boundary_links) + '\n'
           + '### ' + i1_preservation['title'] + '\n\n' + i1_preservation['date'] + '\n\n'
           + i1_preservation['text'] + '\n\n**' + i1_preservation['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in i1_preservation_links) + '\n'
           + '### ' + i1_retention['title'] + '\n\n' + i1_retention['date'] + '\n\n'
           + i1_retention['text'] + '\n\n**' + i1_retention['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in i1_retention_links) + '\n'
           + '### ' + i1_decision['title'] + '\n\n' + i1_decision['date'] + '\n\n'
           + i1_decision['text'] + '\n\n**' + i1_decision['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in i1_decision_links) + '\n'
           + '### ' + i1_transfer['title'] + '\n\n' + i1_transfer['date'] + '\n\n'
           + i1_transfer['text'] + '\n\n**' + i1_transfer['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in i1_transfer_links) + '\n'
           + '### ' + i1_growth['title'] + '\n\n' + i1_growth['date'] + '\n\n'
           + i1_growth['text'] + '\n\n**' + i1_growth['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in i1_growth_links) + '\n'
           + '### ' + i1_end['title'] + '\n\n' + i1_end['date'] + '\n\n'
           + i1_end['text'] + '\n\n**' + i1_end['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in i1_end_links) + '\n'
           + '### ' + i1_past['title'] + '\n\n' + i1_past['date'] + '\n\n'
           + i1_past['text'] + '\n\n**' + i1_past['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in i1_past_links) + '\n'
           + '### ' + i1_weights['title'] + '\n\n' + i1_weights['date'] + '\n\n'
           + i1_weights['text'] + '\n\n**' + i1_weights['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in i1_weights_links) + '\n'
           + '### ' + i1_branch['title'] + '\n\n' + i1_branch['date'] + '\n\n'
           + i1_branch['text'] + '\n\n**' + i1_branch['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in i1_branch_links) + '\n'
           + '### ' + i1_clock['title'] + '\n\n' + i1_clock['date'] + '\n\n'
           + i1_clock['text'] + '\n\n**' + i1_clock['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in i1_clock_links) + '\n'
           + '### ' + i1['title'] + '\n\n' + i1['date'] + '\n\n'
           + i1['text'] + '\n\n**' + i1['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in i1_links) + '\n'
           + '### ' + integration['title'] + '\n\n' + integration['date'] + '\n\n'
           + integration['text'] + '\n\n**' + integration['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in integration_links) + '\n'
           + '### ' + reserve_exit['title'] + '\n\n' + reserve_exit['date'] + '\n\n'
           + reserve_exit['text'] + '\n\n**' + reserve_exit['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in reserve_links) + '\n'
           + '### ' + scale_s2['title'] + '\n\n' + scale_s2['date'] + '\n\n'
           + scale_s2['text'] + '\n\n**' + scale_s2['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in scale_s2_links) + '\n'
           + '### ' + scale_s1['title'] + '\n\n' + scale_s1['date'] + '\n\n'
           + scale_s1['text'] + '\n\n**' + scale_s1['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in scale_s1_links) + '\n'
           + '### ' + weights['title'] + '\n\n' + weights['date'] + '\n\n'
           + weights['text'] + '\n\n**' + weights['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in weights_links) + '\n'
           + '### ' + autonomy['title'] + '\n\n' + autonomy['date'] + '\n\n'
           + autonomy['text'] + '\n\n**' + autonomy['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in autonomy_links) + '\n'
           + '### ' + reactions['title'] + '\n\n' + reactions['date'] + '\n\n'
           + reactions['text'] + '\n\n**' + reactions['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in reaction_links) + '\n'
           + inventory_md
           + '### ' + clock['title'] + '\n\n' + clock['date'] + '\n\n'
           + clock['text'] + '\n\n**' + clock['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + BASE + target + ')\n' for target, label in clock_links) + '\n'
           + '[' + reactions['audit'] + '](' + BASE + dust_path + 'p3_uhr_21_gutachten_v0_1/)\n\n'
           + '### ' + dust_current['title'] + '\n\n' + dust_current['date'] + '\n\n'
           + dust_current['text'] + '\n\n**' + dust_current['status'] + '**\n\n'
           + ''.join('- [' + label + '](' + (BASE + dust_current_report if i == 0 else url) + ')\n'
                     for i, (url, label) in enumerate(dust_current_links))
           + '\n### ' + dust['earlier'] + '\n\n'
           + '- **' + dust['chain'] + '.** ' + dust['chain_result'] + '\n'
           + '- **' + dust['empty'] + '.** ' + dust['empty_result'] + '\n\n'
           + '[' + dust['paper'] + '](' + BASE + dust_methods + ') · '
           + '[' + dust['proof'] + '](' + dust_proof + ')\n\n'
           + dust['scope'] + '\n\n' + dust['lab_text'] + '\n\n'
           + '[' + dust['launch'] + '](' + BASE + dust_app + ') · '
           + '[' + dust['dossier'] + '](' + dust_guide + ') · '
           + '[' + dust['coupling_report'] + '](' + BASE + dust_coupling_report + ') · '
           + '[' + dust['coupling_package'] + '](' + BASE + dust_coupling_package + ') · '
           + '[' + dust['massflow_report'] + '](' + BASE + dust_massflow_report + ') · '
           + '[' + dust['massflow_package'] + '](' + BASE + dust_massflow_package + ') · '
           + '[' + dust['path_phase_report'] + '](' + BASE + dust_path_phase_report + ') · '
           + '[' + dust['path_phase_package'] + '](' + BASE + dust_path_phase_package + ') · '
           + '[' + dust['endpoint_report'] + '](' + BASE + dust_endpoint_report + ') · '
           + '[' + dust['endpoint_package'] + '](' + BASE + dust_endpoint_package + ') · '
           + '[' + dust['recursive_report'] + '](' + BASE + dust_recursive_report + ') · '
           + '[' + dust['recursive_package'] + '](' + BASE + dust_recursive_package + ') · '
           + '[' + dust['waypoint_report'] + '](' + BASE + dust_waypoint_report + ') · '
           + '[' + dust['waypoint_package'] + '](' + BASE + dust_waypoint_package + ') · '
           + '[' + dust['refinement_report'] + '](' + BASE + dust_refinement_report + ') · '
           + '[' + dust['refinement_package'] + '](' + BASE + dust_refinement_package + ') · '
           + '[' + dust['derivation'] + '](' + BASE + dust_derivation + ') · '
           + '[' + dust['report'] + '](' + BASE + dust_report + ') · '
           + '[' + dust['package'] + '](' + BASE + dust_package + ')\n')
    md += '\n## ' + t['tools_title'] + '\n\n' + t['tools_intro'] + '\n\n'
    for item in t['tools']:
        md += '### ' + item['title'] + '\n\n' + item['kind'] + '. ' + item['text'] + '\n\n[' + item['button'] + '](' + canonical('modules/' + item['module'] + '.html') + ')\n\n'
    for card in t['paths']:
        md += '## ' + card['title'] + '\n\n' + card['text'] + '\n\n[' + card['link'] + '](' + canonical(guide) + '#' + card['id'] + ')\n\n'
    md += '## ' + t['priority_title'] + '\n\n' + t['priority_text'] + '\n\n## ' + t['limits_title'] + '\n\n' + t['limits'] + '\n\n'
    for item in t['topics']:
        md += '- [' + item['title'] + '](' + canonical('modules/' + item['module'] + '.html') + '): ' + item['text'] + '\n'
    md += '\n' + t['snapshot'].format(count=len(data['modules']), date=data['snapshot_date']) + '\n\n' + t['window'] + '\n' + data['agent_window']['stop_local'] + '\n'
    return page(path, t['title'], t['description'], body, lang, {'en': 'index.html', 'de': 'de/index.html', 'x-default': 'index.html'}, software=True), md


def guide(path, content, lang):
    t = content[lang]
    body = '<section class="hero compact"><p class="eyebrow">' + E(t['guide_label']) + '</p><h1>' + E(t['guide_title']) + '</h1>' + p(t['guide_lead']) + '</section>'
    md = '# ' + t['guide_title'] + '\n\n' + t['guide_lead'] + '\n\n'
    for section in t['guide']:
        body += '<section class="prose" id="' + section['id'] + '"><h2>' + E(section['title']) + '</h2>'
        md += '## ' + section['title'] + '\n\n'
        for text in section['paragraphs']:
            body += p(text)
            md += text + '\n\n'
        if section.get('code'):
            body += '<pre><code>' + E(section['code']) + '</code></pre>'
            md += '```sh\n' + section['code'] + '\n```\n\n'
        body += '<ul>'
        for item in section['links']:
            url = item['url'] if item['url'].startswith('https://') else rel(path, item['url'])
            body += '<li>' + link(url, item['label']) + '</li>'
            md += '- [' + item['label'] + '](' + (item['url'] if item['url'].startswith('https://') else BASE + item['url']) + ')\n'
        body += '</ul></section>'
        md += '\n'
    return page(path, t['guide_title'], t['guide_lead'], body, lang, {'en': 'guide/index.html', 'de': 'de/guide.html'}), md


def module_page(m, data):
    s, entry = m['source'], m['entry']
    path = 'modules/' + m['id'] + '.html'
    body = '<p class="eyebrow">MODULREGISTER · ' + E(data['snapshot_date']) + '</p><h1>' + E(m['name']) + '</h1>'
    body += '<p><span class="tag">' + E(s['availability']) + '</span> <span class="tag">' + E(m['kind']) + '</span></p>'
    if m['id'] in BROWSER_APPS:
        target, label = BROWSER_APPS[m['id']]
        body += '<div class="actions">' + link(rel(path, target), label, **{'class': 'button'}) + '</div>'
    body += p('Datierter Registerstand, kein Live-Prüfsiegel. SOFTWARE bezeichnet den ausführbaren Prüfweg, nicht eine validierte physische Anwendung. Die Originalangaben bleiben in Deutsch.')
    body += '<section class="prose"><h2>1. Was wird untersucht?</h2>' + p(m['name'])
    body += '<p>' + link(source_url(s['commit'], s['path']), 'Gepinnte Originaldokumentation') + ' · ' + link(REPO + '/commit/' + s['commit'], 'Quellencommit ' + s['commit'][:12]) + '</p>'
    body += '<p>Branch: <code>' + E(s['branch']) + '</code>. <code>' + E(s['commit']) + '</code></p></section>'
    body += '<section class="prose"><h2>2. Was ist dokumentiert?</h2>' + p(m['claim']) + '<ul>'
    md = '# ' + m['name'] + '\n\nRegisterstand: ' + data['snapshot_date'] + '. ' + s['availability'] + ' / ' + m['kind'] + '. Kein Live-Prüfsiegel.\n\n'
    if m['id'] in BROWSER_APPS:
        target, label = BROWSER_APPS[m['id']]
        md += '[' + label + '](' + canonical(target) + ')\n\n'
    md += '## Quelle\n\nBranch: ' + s['branch'] + '\n\nCommit: ' + s['commit'] + '\n\n[Originaldokumentation](' + source_url(s['commit'], s['path']) + ')\n\n## Dokumentierte Aussage\n\n' + m['claim'] + '\n\n'
    for ev in m['evidence']:
        url = source_url(s['commit'], ev['path'])
        body += '<li>' + link(url, ev['path']) + p(ev['summary']) + '</li>'
        md += '- [' + ev['path'] + '](' + url + '): ' + ev['summary'] + '\n'
    body += '</ul>' + p('Evidenzberichte behalten ihre eigenen Prüfrevisionen. Ein Quellenpin belegt weder einen neuen Lauf noch unabhängige externe Begutachtung.') + '</section>'
    body += '<section class="prose"><h2>3. Wie lässt sich das prüfen?</h2>' + p(m['prerequisites'])
    md += '\n## Reproduzieren\n\n' + m['prerequisites'] + '\n\n'
    if entry['commands']:
        dirname = 'x6-' + m['id']
        commands = ['git clone --branch ' + shlex.quote(s['branch']) + ' ' + REPO + '.git ' + dirname,
                    'cd ' + dirname, 'git checkout --detach ' + s['commit']]
        if entry['archive']:
            a = entry['archive']
            dest = '/tmp/x6-hub-' + m['id']
            commands += ['python3 -m zipfile -e ' + shlex.quote(a['path']) + ' ' + dest,
                         'cd ' + shlex.quote(dest + '/' + a['root'])]
        elif entry['cwd'] != '.':
            commands += ['cd ' + shlex.quote(entry['cwd'])]
        commands += entry['commands']
        code = '\n'.join(commands)
        body += p('In einem neuen Ordner ausführen; vorhandene Ausgabeordner nicht überschreiben. Voraussetzungen und paketbezogene Hinweise in der Originaldokumentation beachten.') + '<pre><code>' + E(code) + '</code></pre>'
        md += 'Neue Arbeits- und Ausgabeordner verwenden; Voraussetzungen aus der Originaldokumentation beachten.\n\n```sh\n' + code + '\n```\n\n'
    body += '<h3>Erwartete Ausgabe</h3>' + p(entry['expected']) + '</section><section class="note"><h2>4. Was bleibt offen?</h2>' + p(m['next_acceptance']) + '</section>'
    md += 'Erwartete Ausgabe: ' + entry['expected'] + '\n\n## Offene Prüfung\n\n' + m['next_acceptance'] + '\n\nEvidenzberichte behalten ihre eigenen Prüfrevisionen. Keine neue Ausführung, externe Begutachtung oder physische Qualifikation durch diese Darstellung.\n'
    return page(path, m['name'], m['claim'][:240], body, 'de'), md


def catalogue(data):
    path = 'modules/index.html'
    body = '<p class="eyebrow">RESEARCH INDEX · DE / EN</p><h1>Module und Evidenz</h1>'
    body += p(f"{len(data['modules'])} Module · Registerstand {data['snapshot_date']}. Originalangaben in Deutsch; English introductions are available in the start guide.")
    body += p('MAIN / BRANCH_ONLY beschreiben den Quellenort. SOFTWARE / CONCEPT / DOSSIER beschreiben den dokumentierten Prüfweg. Keine dieser Angaben ist ein Qualitäts- oder Hardware-Prüfsiegel.')
    body += '<p>' + link('../guide/index.html', 'English guide to evidence and reproduction') + ' · ' + link('../MODULE_REGISTRY.json', 'Authoritative JSON register') + '</p>'
    body += '<form class="filters" id="filters" hidden role="search"><div><label for="search">Module durchsuchen / Search modules</label><input id="search" type="search" placeholder="Lorentz, Signal, RAX, Sagnac …"></div><div><label for="kind">Art / Kind</label><select id="kind"><option value="">Alle / All</option><option>SOFTWARE</option><option>CONCEPT</option><option>DOSSIER</option></select></div><div><label for="availability">Quelle / Source</label><select id="availability"><option value="">Alle / All</option><option>MAIN</option><option>BRANCH_ONLY</option></select></div><button type="reset">Zurücksetzen / Reset</button></form>'
    body += '<p id="count" role="status" aria-live="polite">' + str(len(data['modules'])) + ' Module</p><p id="empty" hidden>Keine Treffer / No matches. Filter ändern oder zurücksetzen.</p><div class="module-list">'
    md = '# Module und Evidenz\n\nRegisterstand: ' + data['snapshot_date'] + '. Kein Live-Prüfsiegel. Originalangaben in Deutsch.\n\n'
    for m in data['modules']:
        body += '<article class="module" data-kind="' + E(m['kind']) + '" data-availability="' + E(m['source']['availability']) + '"><div><span class="tag">' + E(m['source']['availability']) + '</span> <span class="tag">' + E(m['kind']) + '</span></div><h2>' + link(m['id'] + '.html', m['name']) + '</h2>' + p(m['claim'])
        if m['id'] in BROWSER_APPS:
            target, label = BROWSER_APPS[m['id']]
            body += link(rel(path, target), label, **{'class': 'button secondary'})
        body += '</article>'
        md += '- [' + m['name'] + '](' + BASE + 'modules/' + m['id'] + '.md): ' + m['source']['availability'] + ' / ' + m['kind'] + '. ' + m['claim'] + '\n'
        if m['id'] in BROWSER_APPS:
            target, label = BROWSER_APPS[m['id']]
            md += '  [' + label + '](' + canonical(target) + ')\n'
    body += '</div>'
    return page(path, 'Module und Evidenz', 'Durchsuchbarer Forschungsindex mit Quellenpins, Evidenz, Reproduktion und offenen Abnahmen.', body, 'de', script=True), md


def outputs():
    data = json.loads((ROOT / 'MODULE_REGISTRY.json').read_text())
    content = json.loads((ROOT / 'docs/hub/content.json').read_text())
    out = {}
    def add(path, pair):
        out[path], out[str(Path(path).with_suffix('.md'))] = pair[0], pair[1].rstrip() + "\n"
    add('index.html', home('index.html', data, content, 'en'))
    add('de/index.html', home('de/index.html', data, content, 'de'))
    add('guide/index.html', guide('guide/index.html', content, 'en'))
    add('de/guide.html', guide('de/guide.html', content, 'de'))
    add('modules/index.html', catalogue(data))
    for m in data['modules']:
        add('modules/' + m['id'] + '.html', module_page(m, data))
    for path, pair in wiki_outputs(page, link, rel, canonical).items():
        add(path, pair)
    out['sitemap.xml'] = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join('  <url><loc>' + canonical(path) + '</loc></url>\n' for path in sorted(out) if path.endswith('.html')) + '</urlset>\n'
    digest = hashlib.sha256((ROOT / 'MODULE_REGISTRY.json').read_bytes()).hexdigest()
    index = {'schema': 'x6.research-hub-index/1', 'registry_snapshot_date': data['snapshot_date'],
             'registry_url': BASE + 'MODULE_REGISTRY.json', 'registry_sha256': digest,
             'scope': 'Navigation only. Source availability and executable kind are not evidence of physical validity.',
             'modules': [{'id': m['id'], 'name': m['name'], 'url': BASE + 'modules/' + m['id'] + '.html',
                          'markdown_url': BASE + 'modules/' + m['id'] + '.md', 'kind': m['kind'],
                          'source': m['source']} for m in data['modules']]}
    out['hub-index.json'] = json.dumps(index, ensure_ascii=False, indent=2) + '\n'
    out['llms.txt'] = '''# X6 Spectral Astrolabium

> Open research software for signal validation, finite spectral graph references and Lorentzian causal-order research. Maintained by Thomas Gfeller. Public research preview.

The module register is a dated source of truth, not a live qualification badge.
MAIN/BRANCH_ONLY identify source locations; SOFTWARE/CONCEPT/DOSSIER identify
entry-point kinds. Exact finite calculations, synthetic simulations, archived
laboratory data and new physical measurements have different evidence scopes.
Internal counterchecks are not independent person-level review. No validated
quantum processor, general spacetime theory or industrial filter superiority is claimed.
Use the specific source commit and the evidence report's own revision when citing.
Original contributions use Apache-2.0; third-party works and data retain their
separate terms, including CC BY-NC 4.0 for the included Paderborn data.
This optional navigation file neither grants access nor guarantees indexing,
ranking, inclusion in AI responses or permission to reuse third-party material.

## Start

''' + f'''- [English overview]({BASE}index.md)
- [Deutscher Einstieg]({BASE}de/index.md)
- [English reproduction and evidence guide]({BASE}guide/index.md)
- [Deutsche Anleitung]({BASE}de/guide.md)
- [Wiki auf Deutsch]({BASE}wiki/de/index.md)
- [English wiki]({BASE}wiki/en/index.md)
- [Module summaries and links]({BASE}modules/index.md)
- [Authoritative module register]({BASE}MODULE_REGISTRY.json)
- [Derived navigation index]({BASE}hub-index.json)
- [Citation metadata]({BASE}CITATION.cff)
- [License scope]({BASE}LICENSE_SCOPE.md)

## Modules

''' + ''.join('- [' + m['name'] + '](' + BASE + 'modules/' + m['id'] + '.md): ' + m['source']['availability'] + ' / ' + m['kind'] + '\n' for m in data['modules'])
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--write', action='store_true')
    group.add_argument('--check', action='store_true')
    args = parser.parse_args()
    result = outputs()
    stale = []
    for path, value in result.items():
        target = ROOT / path
        if args.write:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(value, encoding='utf-8')
        elif not target.is_file() or target.read_text(encoding='utf-8') != value:
            stale.append(path)
    for folder in ['modules', 'guide', 'de']:
        for target in (ROOT / folder).glob('*'):
            path = target.relative_to(ROOT).as_posix()
            if target.suffix in {'.md', '.html'} and path not in result:
                stale.append(path + ' (obsolete generated page; review before removal)')
    if stale:
        raise SystemExit('FAIL stale hub outputs: ' + ', '.join(stale))
    print(json.dumps({'status': 'PASS', 'generated_files': len(result), 'mode': 'write' if args.write else 'check'}))


if __name__ == '__main__':
    main()
