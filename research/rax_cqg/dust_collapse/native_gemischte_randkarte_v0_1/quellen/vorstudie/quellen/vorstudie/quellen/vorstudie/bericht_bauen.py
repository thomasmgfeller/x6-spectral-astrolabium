"""Render the complete report with the pinned presentation-only source renderer.

Default execution writes only the report; --check compares it without writing.
No scientific code from the source renderer is executed. No network is needed.
"""
from __future__ import annotations

import argparse
from hashlib import sha256
import html
import importlib.util
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

if not __debug__:
    raise RuntimeError('Active assertions are required; do not use Python -O.')
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
NAME = 'CST_DUST_Fruehe_Randkovektoren.html'
RENDERER_SHA = '1390622b6d12c4cde9a717e03cd5c581fafcb179b7583e96de286594d1f5c845'


def build():
    renderer = ROOT / 'quellen/vorstudie/bericht_basis.py'
    assert sha256(renderer.read_bytes()).hexdigest() == RENDERER_SHA
    spec = importlib.util.spec_from_file_location('pinned_presentation_only', renderer)
    basis = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(basis)
    source = (ROOT / 'README.md').read_text(encoding='utf-8')
    result = json.loads((ROOT / 'Integrationsregister.json').read_text(encoding='utf-8'))
    assert result['execution_status'] == 'PASS'
    assert result['P3'] == 'HOLD'
    assert result['counts']['cases'] == 32
    assert result['counts']['boundary_components'] == 576
    assert result['counts']['early_clock_differences'] == 64
    assert result['counts']['pairs'] == 16
    assert 'P3 HOLD' in source and 'NEXT_CONTRACT_NOT_RUN' in source
    local_targets = {}

    def adapt(match):
        label, target = match.groups()
        parsed = urlsplit(target)
        if target.startswith('#') or parsed.scheme or parsed.netloc:
            return match.group(0)
        assert parsed.path and not parsed.query and not parsed.fragment
        path = (ROOT / parsed.path).resolve()
        assert ROOT in path.parents and (path.is_file() or path.name == 'Validierung.json')
        fragment = '#companion-' + str(len(local_targets))
        assert fragment not in source
        local_targets[fragment] = target
        return '[' + label + '](' + fragment + ')'

    prepared = re.sub(r'\[([^\]]+)\]\(([^\s)]+)\)', adapt, source)
    rendered = basis.render_markdown(prepared)
    toc = '\n'.join('<li><a href="#' + ident + '">' + basis.inline(title) + '</a></li>'
                    for level, title, ident in rendered['headings'] if level == 2)
    counts = result['early_clock_comparison_counts']
    sep = counts.get('UNIFORMLY_SEPARATED', 0)
    equal = counts.get('EXACT_EQUAL', 0)
    opened = counts.get('OPEN', 0)
    extra_css = '\n.status {grid-template-columns:1fr 1fr 1fr;} .mathnote{font-size:16px;}\n'
    document = f'''<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Frühe mathematische Randkovektoren in 32 stationären CST-DUST-Archivfällen: vollständige Ableitungen und exakte rationale Intervallprüfung.">
<meta name="source-readme-sha256" content="{sha256(source.encode()).hexdigest()}">
<title>{html.escape(rendered['title'])}</title><style>{basis.CSS}{extra_css}</style></head>
<body><a class="skip" href="#bericht">Zum vollständigen Bericht</a><div class="page">
<header class="masthead"><p class="eyebrow">X6 · CST-DUST · Mathematische Randdaten</p>
<h1>{basis.inline(rendered['title'])}</h1><p class="edition">8. Dezember 2026 · Vollständiger Bericht und exakte Prüfbilanz</p></header>
<div class="status" role="group" aria-label="Prüfumfang und wissenschaftlicher Status">
<p class="status-card"><span class="status-label">Geprüfte Lösungen</span><span class="status-value pass">32 / 32</span><span class="status-code">18 Komponenten je Fall · 576 rationale Einschließungen</span></p>
<p class="status-card"><span class="status-label">Frühe Uhrkomponenten</span><span class="status-value">{sep} getrennt · {opened} offen</span><span class="status-code">{equal} exakt gleich · 16 Paare · Δ = N26 − N25</span></p>
<p class="status-card"><span class="status-label">Physikalischer P3-Test</span><span class="status-value hold">HOLD</span><span class="status-code">8 Pilotradien und 60 Prüfpunkte NOT_RUN</span></p></div>
<p class="condition">Die geprüften Größen sind Ableitungen der stationären Wirkung des ausdrücklich benannten modifizierten Paarkerns. Ihre Normierung, der gemeinsame Parameterbereich und die Grenzen der physikalischen Interpretation sind Bestandteil des Ergebnisses.</p>
<nav class="contents" aria-label="Inhaltsverzeichnis"><p class="contents-title">Inhalt</p><ol>{toc}</ol></nav>
<main id="bericht"><article>{rendered['body']}</article></main>
<p class="footer">CST-DUST · Frühe Randkovektoren · Ohne externe Schriftarten, Skripte oder Renderdienste. Alle lokalen Begleitdateien gehören zum vollständigen Prüfpaket.</p>
</div></body></html>\n'''
    for fragment, target in local_targets.items():
        before = 'href="' + html.escape(fragment, quote=True) + '"'
        assert document.count(before) == 1
        document = document.replace(before, 'href="' + html.escape(target, quote=True) + '"')
    checker = basis.StructureCheck()
    checker.feed(document)
    checker.close()
    assert not checker.stack
    assert checker.heading_count == len(rendered['headings'])
    assert checker.table_count == len(rendered['table_shapes'])
    assert checker.cells_count == sum((rows + 1) * cols for rows, cols in rendered['table_shapes'])
    visible = basis.plaintext(document)
    for unit in rendered['required_units']:
        assert unit in visible, 'Missing report text: ' + unit[:120]
    for target in checker.hrefs:
        if target.startswith('#'):
            assert target[1:] in checker.ids
        elif urlsplit(target).scheme:
            assert urlsplit(target).scheme == 'https'
        else:
            path = (ROOT / target).resolve()
            assert ROOT in path.parents and (path.is_file() or path.name == 'Validierung.json')
    assert not re.search(r'@import|url\s*\(|<script', document, flags=re.I)
    return document, {'status':'PASS', 'source_readme_sha256':sha256(source.encode()).hexdigest(),
                      'html_sha256':sha256(document.encode()).hexdigest(),
                      'headings':checker.heading_count, 'tables':checker.table_count,
                      'table_cells':checker.cells_count, 'source_text_units_preserved':len(rendered['required_units']),
                      'external_render_resources':0, 'scripts':0,
                      'quality_assurance':'STRUCTURAL_AND_SOURCE_PRESERVATION_CHECKS',
                      'visual_browser_check':'NOT_RUN_BROWSER_UNAVAILABLE'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    document, summary = build()
    path = ROOT / NAME
    if args.check:
        assert path.read_bytes() == document.encode(), 'Report differs from deterministic build'
    else:
        path.write_bytes(document.encode())
    print(json.dumps(summary, ensure_ascii=False, sort_keys=True))


if __name__ == '__main__':
    main()
