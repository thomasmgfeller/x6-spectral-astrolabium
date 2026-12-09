"""Build the complete German report with a pinned, presentation-only renderer.

No scientific entry point from the preserved renderer is executed. The report
preserves every Markdown text unit and checks its numerical summary against
the completed audit registers. No network asset or JavaScript is required.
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
import sys
from urllib.parse import urlsplit

if not __debug__:
    raise RuntimeError('Run without -O: report validation requires active assertions.')
sys.dont_write_bytecode = True

ROOT = Path(__file__).resolve().parent
REPORT = ROOT / 'CST_DUST_Reduzierte_Native_Verklebung.html'
RENDERER_SHA256 = '1390622b6d12c4cde9a717e03cd5c581fafcb179b7583e96de286594d1f5c845'


def read_json(name):
    return json.loads((ROOT / name).read_text(encoding='utf-8'))


def decimal8(value):
    scaled = Fraction(value) * 100_000_000
    assert scaled.denominator == 1
    return f'{Decimal(scaled.numerator) / Decimal(100_000_000):.8f}'.replace('-', '−')


def prepare_companion_links(source):
    """Adapt verified local links to the unchanged renderer's URL grammar.

    The old renderer accepts HTTPS and fragment URLs only. Temporary fragments
    preserve link labels during rendering; the final HTML restores the exact
    original local target after checking that it belongs to this study.
    """
    targets = {}
    def replace(match):
        label, target = match.groups()
        parsed = urlsplit(target)
        if target.startswith('#') or parsed.scheme or parsed.netloc:
            return match.group(0)
        assert parsed.path and not parsed.query and not parsed.fragment
        path = (ROOT / parsed.path).resolve()
        assert ROOT in path.parents, 'Companion link escapes this study'
        assert path.is_file() or path == ROOT / 'Validierung.json'
        fragment = '#local-companion-' + str(len(targets))
        assert fragment not in source
        targets[fragment] = target
        return '[' + label + '](' + fragment + ')'
    prepared = re.sub(r'\[([^\]]+)\]\(([^\s)]+)\)', replace, source)
    return prepared, targets


def verify_report_numbers(source):
    integration = read_json('Integrationsregister.json')
    provenance = read_json('audit_herkunft/SUMMARY.json')
    intervals = read_json('audit_intervalle/SUMMARY.json')
    assert integration['execution_status'] == intervals['execution_status'] == 'PASS'
    summary = integration['summary']
    assert summary['kernel_cases'] == 64 and summary['archive_cases'] == 32
    assert summary['pure_BD_excluded'] == 32
    assert summary['archived_pairs_uniform_reduced_existence'] == 32
    assert summary['whole_current_old_projection_unique_and_regular'] == 9
    assert summary['whole_current_old_projection_inclusion_not_certified'] == 23
    assert provenance['full_certificates_replayed'] == 32
    assert integration['P3'] == 'HOLD'
    assert integration['pilot_radii'] == '8 NOT_RUN'
    assert integration['P3_checkpoints'] == '60 NOT_RUN'
    witness = intervals['common_pure_BD_w21_witness']
    for group in ('N25_heavy', 'N25_light', 'N26_heavy', 'N26_light'):
        bounds = witness['groups'][group]['outer_rational_grid']
        displayed = ', '.join(decimal8(value) for value in bounds)
        row = '| ' + group.replace('_', ' ') + ' | [' + displayed + '] |'
        assert row in source, 'Whole-box witness row differs from its register: ' + group
    global_bounds = summary['common_pure_w21_outer_bound']
    assert list(map(Fraction, global_bounds)) == list(map(Fraction, witness['global']['outer_rational_grid']))
    sentence = decimal8(global_bounds[0]) + ' ≤ F_w21,pure ≤ ' + decimal8(global_bounds[1]) + ' < 0.'
    assert sentence in source
    assert Fraction(summary['maximum_full_contraction_upper']) == Fraction('0.007420014988593859')
    assert Fraction(summary['maximum_full_image_upper']) == Fraction('0.045820289989903262')
    assert 'q_max ≤ 0.007420014988593859 < 1' in source
    assert 'b_max ≤ 0.045820289989903262 < 1' in source
    assert summary['held_clock_collar_is_initial_ideal'] is False
    assert summary['common_old_collar_case_counts'] == {'heavy': 16, 'light': 16}
    assert 'NEXT_CONTRACT_NOT_RUN' in source
    assert 'FAIL_GEOMETRIC_KERNEL_IDENTIFICATION' in source
    assert 'Physikalischer Randimpuls und Materietransfer NOT_DERIVED' in source
    return summary


def build():
    manifest = read_json('Bericht_Herkunft.json')
    assert len(manifest['files']) == 1
    entry = manifest['files'][0]
    renderer = (ROOT / 'bericht_basis.py').read_bytes()
    assert entry['local'] == 'bericht_basis.py'
    assert len(renderer) == entry['bytes']
    assert sha256(renderer).hexdigest() == entry['sha256'] == RENDERER_SHA256
    spec = importlib.util.spec_from_file_location('presentation_basis', ROOT / 'bericht_basis.py')
    basis = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(basis)
    source = (ROOT / 'README.md').read_text(encoding='utf-8')
    summary = verify_report_numbers(source)
    rendering_source, companion_targets = prepare_companion_links(source)
    rendered = basis.render_markdown(rendering_source)
    toc = '\n'.join('<li><a href="#' + ident + '">' + basis.inline(title) + '</a></li>'
                    for level, title, ident in rendered['headings'] if level == 2)
    source_hash = sha256(source.encode('utf-8')).hexdigest()
    document = f'''<!doctype html>
<html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Vollständige reduzierte native Verklebung: 26 freie Gleichungen, 64 geprüfte Fälle, 32 reine BD-Ausschlüsse und 32 uniforme Archivzertifikate.">
<meta name="source-readme-sha256" content="{source_hash}">
<title>{html.escape(rendered['title'])}</title><style>{basis.CSS}</style></head>
<body><a class="skip" href="#bericht">Zum vollständigen Bericht</a><div class="page">
<header class="masthead"><p class="eyebrow">X6 · CST-DUST · Vollständige stationäre Gleichungen</p>
<h1>{basis.inline(rendered['title'])}</h1>
<p class="edition">8. Dezember 2026 · Exakte Algebra und rationale Intervallzertifikate</p></header>
<div class="status" role="group" aria-label="Reiner Kern, Archivmodell und physikalischer Status">
<p class="status-card"><span class="status-label">Reiner geometrischer BD-Kern</span><span class="status-value excluded">32 / 32 ausgeschlossen</span><span class="status-code">Striktes Gegenzeugnis auf den gesamten untersuchten Boxen.</span></p>
<p class="status-card"><span class="status-label">Dokumentierter modifizierter Paarkern</span><span class="status-value pass">32 / 32 uniform zertifiziert</span><span class="status-code">Reduzierte Existenz für alle gehaltenen Parameter. In 9 Fällen Eindeutigkeit auf der ganzen alten Projektionsbox.</span></p>
<p class="status-card"><span class="status-label">Physikalischer P3-Test</span><span class="status-value hold">HOLD</span><span class="status-code">8 Pilotradien und 60 Prüfpunkte NOT_RUN.</span></p></div>
<p class="condition">Die Zertifikate gelten für die ausdrücklich benannte Wirkungsfassung. Eine physikalische Auswahl des modifizierten Kerns, gemeinsame vollständige Anfangsdaten und physikalische Randimpulse sind damit nicht hergeleitet. Bei 23 Fällen bleibt die reduzierte Eindeutigkeit auf das kompatible Urbild der ursprünglichen Vollbox begrenzt.</p>
<nav class="contents" aria-label="Inhaltsverzeichnis"><p class="contents-title">Inhalt</p><ol>{toc}</ol></nav>
<main id="bericht"><article>{rendered['body']}</article></main>
<p class="footer">CST-DUST · Reduzierte native Verklebung · Vollständiger Bericht ohne externe Renderressourcen. Die verlinkten lokalen Herleitungen, Register und Prüfer sind im vollständigen Prüfpaket enthalten.</p>
</div></body></html>
'''
    for fragment, target in companion_targets.items():
        before = 'href="' + html.escape(fragment, quote=True) + '"'
        after = 'href="' + html.escape(target, quote=True) + '"'
        assert document.count(before) == 1
        document = document.replace(before, after)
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
    local_links = []
    for target in checker.hrefs:
        if target.startswith('#'):
            assert target[1:] in checker.ids
            continue
        parsed = urlsplit(target)
        if parsed.scheme or parsed.netloc:
            assert parsed.scheme == 'https', 'Unexpected external link scheme'
            continue
        path = (ROOT / parsed.path).resolve()
        assert ROOT in path.parents, 'Local link escapes the complete study'
        # The summary is finalized by alles_pruefen after this HTML is built.
        assert path.is_file() or path == ROOT / 'Validierung.json', 'Missing companion: ' + target
        local_links.append(parsed.path)
    assert not re.search(r'@import|url\s*\(', basis.CSS, flags=re.I)
    return document, {
        'status': 'PASS', 'source_readme_sha256': source_hash,
        'html_sha256': sha256(document.encode('utf-8')).hexdigest(),
        'source_text_units_preserved': len(rendered['required_units']),
        'headings': checker.heading_count, 'tables': checker.table_count,
        'table_cells': checker.cells_count, 'scripts': 0,
        'external_rendering_resources': 0,
        'exact_whole_box_witness_rows_checked': 4,
        'full_certificate_bounds_checked': 2,
        'local_companion_links': sorted(set(local_links)),
        'whole_projection_unique_and_regular': summary['whole_current_old_projection_unique_and_regular'],
        'visual_browser_check': 'NOT_RUN_BROWSER_UNAVAILABLE; structural and source-preservation checks only',
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    document, result = build()
    encoded = document.encode('utf-8')
    if args.check:
        assert REPORT.read_bytes() == encoded, 'HTML differs from fresh build'
    else:
        REPORT.write_bytes(encoded)
    print(json.dumps(result, sort_keys=True, ensure_ascii=False))


if __name__ == '__main__':
    main()
