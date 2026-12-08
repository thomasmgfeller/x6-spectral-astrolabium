"""Build a self-contained, source-preserving HTML report without network assets.

The preserved presentation-only basis is pinned in Bericht_Herkunft.json.
Its old scientific build() entry point is never called. This file uses only
the reusable renderer, static structure checks and CSS.
"""
from __future__ import annotations

import argparse
from decimal import Decimal
from fractions import Fraction
from hashlib import sha256
import html
import importlib.util
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
REPORT = ROOT / 'CST_DUST_Native_Randrelation.html'


def decimal8(value):
    q = Fraction(value)
    scaled = q * 100_000_000
    assert scaled.denominator == 1
    return f'{Decimal(scaled.numerator) / Decimal(100_000_000):.8f}'


def build():
    manifest = json.loads((ROOT / 'Bericht_Herkunft.json').read_text())
    expected = manifest['files'][0]['sha256']
    assert sha256((ROOT / 'bericht_basis.py').read_bytes()).hexdigest() == expected
    spec = importlib.util.spec_from_file_location('presentation_basis', ROOT / 'bericht_basis.py')
    basis = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(basis)
    source = (ROOT / 'README.md').read_text(encoding='utf-8')
    summary = json.loads((ROOT / 'audit_archiv/SUMMARY.json').read_text())
    for group in ('N25_heavy', 'N25_light', 'N26_heavy', 'N26_light'):
        data = summary['groups'][group]['bounds']
        d = ', '.join(decimal8(v) for v in data['D_raw']['rational_outer_enclosure'])
        w = ', '.join(decimal8(v) for v in data['w_over_W']['rational_outer_enclosure'])
        row = '| ' + group.replace('_', ' ') + ' | [' + d + '] | [' + w + '] |'
        assert row in source, 'Archive table differs from its exact register: ' + group
    for key in ('r_minus_L', 'tau_minus_r'):
        value = summary['groups']['all']['bounds'][key]['rational_outer_enclosure'][0]
        assert decimal8(value) in source
    rendered = basis.render_markdown(source)
    toc = '\n'.join('<li><a href="#' + ident + '">' + basis.inline(title) + '</a></li>'
                    for level, title, ident in rendered['headings'] if level == 2)
    source_hash = sha256(source.encode('utf-8')).hexdigest()
    document = f'''<!doctype html>
<html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Exakte bedingte native Randrelation der N25-/N26-Blöcke, 32 Archivboxen und Zwei-Komponenten-Verklebungszertifikat.">
<meta name="source-readme-sha256" content="{source_hash}">
<title>{html.escape(rendered['title'])}</title><style>{basis.CSS}</style></head>
<body><a class="skip" href="#bericht">Zum vollständigen Bericht</a><div class="page">
<header class="masthead"><p class="eyebrow">X6 · CST-DUST · Endlicher Wirkungsvertrag</p>
<h1>{basis.inline(rendered['title'])}</h1>
<p class="edition">8. Dezember 2026 · Exakte Algebra und rationale Intervallzertifikate</p></header>
<div class="status" role="group" aria-label="Bedingte Lösung, Archivprüfung und P3-Status">
<p class="status-card"><span class="status-label">Bedingter neuer Block</span><span class="status-value pass">Eindeutig oder leer</span><span class="status-code">Vollständige Zulässigkeit und Rang geprüft.</span></p>
<p class="status-card"><span class="status-label">Ganze alte Archiv-Uhrboxen</span><span class="status-value pass">32 / 32 zulässig</span><span class="status-code">48 neue Paare · 352 Kovektorkomponenten eingeschlossen.</span></p>
<p class="status-card"><span class="status-label">Physischer P3-Test</span><span class="status-value hold">HOLD</span><span class="status-code">8 Pilotradien und 60 Prüfpunkte NOT_RUN.</span></p></div>
<p class="condition">Der neue Block ist bedingt exakt gelöst. Eine gemeinsame vollständige alte Belegung kann beide Anschlüsse unter demselben alten Wirkungsvertrag nicht zugleich erfüllen. Gemeinsame kleinere Anfangsdaten sind dadurch nicht ausgeschlossen. Physischer Materietransfer und Randimpuls bleiben <strong>NOT_DERIVED</strong>.</p>
<nav class="contents" aria-label="Inhaltsverzeichnis"><p class="contents-title">Inhalt</p><ol>{toc}</ol></nav>
<main id="bericht"><article>{rendered['body']}</article></main>
<p class="footer">CST-DUST · Native Randrelation · Vollständiger Bericht ohne externe Renderressourcen</p>
</div></body></html>
'''
    checker = basis.StructureCheck()
    checker.feed(document)
    checker.close()
    assert not checker.stack
    assert checker.heading_count == len(rendered['headings'])
    assert checker.table_count == len(rendered['table_shapes'])
    assert checker.cells_count == sum((rows + 1) * cols for rows, cols in rendered['table_shapes'])
    visible = basis.plaintext(document)
    for unit in rendered['required_units']:
        assert unit in visible, 'Missing source text: ' + unit[:100]
    for target in checker.hrefs:
        assert not target.startswith('#') or target[1:] in checker.ids
    assert not re.search(r'@import|url\s*\(', basis.CSS, flags=re.I)
    return document, {
        'status': 'PASS', 'source_readme_sha256': source_hash,
        'html_sha256': sha256(document.encode('utf-8')).hexdigest(),
        'source_text_units_preserved': len(rendered['required_units']),
        'headings': checker.heading_count, 'tables': checker.table_count,
        'table_cells': checker.cells_count, 'scripts': 0,
        'external_rendering_resources': 0, 'exact_archive_table_rows_checked': 4,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    document, result = build()
    if args.check:
        assert REPORT.read_bytes() == document.encode('utf-8'), 'HTML differs from fresh build'
    else:
        REPORT.write_bytes(document.encode('utf-8'))
    print(json.dumps(result, sort_keys=True, ensure_ascii=False))


if __name__ == '__main__':
    main()
