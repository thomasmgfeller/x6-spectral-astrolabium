"""Render/check the complete report using the pinned presentation-only renderer.

The ordinary invocation and --check are read-only. --write explicitly creates
the HTML. No scientific computation or network access is performed.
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
    raise RuntimeError("Active assertions are required; do not use Python -O.")
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
NAME = "CST_DUST_Randantwort_Blocknorm.html"
RENDERER_SHA = "1390622b6d12c4cde9a717e03cd5c581fafcb179b7583e96de286594d1f5c845"


def local_file(target):
    parsed = urlsplit(target)
    assert parsed.path and not parsed.query and not parsed.fragment
    path = (ROOT / parsed.path).resolve()
    assert ROOT in path.parents
    assert path.is_file() or path == ROOT / "Validierung.json", target
    return path


def build():
    renderer = ROOT / "quellen/vorstudie/quellen/vorstudie/quellen/vorstudie/bericht_basis.py"
    assert sha256(renderer.read_bytes()).hexdigest() == RENDERER_SHA
    spec = importlib.util.spec_from_file_location("pinned_blocknorm_presentation_only", renderer)
    basis = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(basis)
    source = (ROOT / "README.md").read_text(encoding="utf-8")
    result = json.loads((ROOT / "Integrationsregister.json").read_text(encoding="utf-8"))
    assert result["execution_status"] == "PASS"
    assert result["P3"] == "HOLD"
    assert result["pilot_radii"] == "8 NOT_RUN" and result["P3_checkpoints"] == "60 NOT_RUN"
    assert result["counts"]["scientific_cases"] == 8
    assert result["combined_rank_counts"] == {"UNIFORM_RANK_FOUR":32,"OPEN":0}
    assert result["combined_sign_counts"] == {"NEGATIVE":18,"POSITIVE":14}
    assert result["next_contract"] == "NEXT_CONTRACT_NOT_RUN"
    assert "P3 HOLD" in source and "NEXT_CONTRACT_NOT_RUN" in source
    local_targets = {}

    def adapt(match):
        label, target = match.groups()
        parsed = urlsplit(target)
        if target.startswith("#") or parsed.scheme or parsed.netloc:
            return match.group(0)
        local_file(target)
        fragment = "#companion-" + str(len(local_targets))
        assert fragment not in source
        local_targets[fragment] = target
        return "[" + label + "](" + fragment + ")"

    prepared = re.sub(r"\[([^\]]+)\]\(([^\s)]+)\)", adapt, source)
    rendered = basis.render_markdown(prepared)
    toc = "\n".join('<li><a href="#' + ident + '">' + basis.inline(title) + "</a></li>"
                    for level, title, ident in rendered["headings"] if level == 2)
    extra_css = """
.status {grid-template-columns:1fr 1.35fr .85fr;}
@media(max-width:760px) {
  .status {grid-template-columns:1fr;}
  .status-card:last-child {grid-column:auto;}
}
"""
    document = f'''<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Fester exakter Blocknormtest schliesst alle acht offenen Randantwortfälle. Zusammen 32 von 32 uniforme Rang-vier-Zertifikate, P3 HOLD.">
<meta name="source-readme-sha256" content="{sha256(source.encode()).hexdigest()}">
<title>{html.escape(rendered['title'])}</title><style>{basis.CSS}{extra_css}</style></head>
<body><a class="skip" href="#bericht">Zum vollständigen Bericht</a><div class="page">
<header class="masthead"><p class="eyebrow">X6 · CST-DUST · Feste Blocknorm</p>
<h1>{basis.inline(rendered['title'])}</h1><p class="edition">9. Dezember 2026 · Vollständiger Bericht und exakte Prüfbilanz</p></header>
<div class="status" role="group" aria-label="Prüfumfang und wissenschaftlicher Status">
<p class="status-card"><span class="status-label">Neu geprüfte Archivfälle</span><span class="status-value">8 Fälle</span><span class="status-code">Unveränderte 4×4-Blöcke · zwei getrennte Rechnungen</span></p>
<p class="status-card"><span class="status-label">Gemeinsame Rangbilanz</span><span class="status-value">32 von 32 zertifiziert</span><span class="status-code">24 frühere und 8 neue Uniformzertifikate</span></p>
<p class="status-card"><span class="status-label">Physikalischer P3-Test</span><span class="status-value hold">HOLD</span><span class="status-code">8 Pilotradien und 60 Prüfpunkte NOT_RUN</span></p></div>
<p class="condition">Die Ergebnisse betreffen die lokale mathematische Antwort des vollständig stationären Randproblems mit dem ausdrücklich benannten modifizierten Paarkern. Ein Rangbefund erweitert keine einelementigen Parameterbereiche und begründet keine physikalische Präparation oder retardierte Entwicklung.</p>
<nav class="contents" aria-label="Inhaltsverzeichnis"><p class="contents-title">Inhalt</p><ol>{toc}</ol></nav>
<main id="bericht"><article>{rendered['body']}</article></main>
<p class="footer">CST-DUST · Feste Blocknorm · Ohne externe Schriftarten, Skripte oder Renderdienste. Alle lokalen Begleitdateien gehören zum vollständigen Prüfpaket.</p>
</div></body></html>\n'''
    for fragment, target in local_targets.items():
        before = 'href="' + html.escape(fragment, quote=True) + '"'
        assert document.count(before) == 1
        document = document.replace(before, 'href="' + html.escape(target, quote=True) + '"')
    checker = basis.StructureCheck()
    checker.feed(document)
    checker.close()
    assert not checker.stack
    assert checker.heading_count == len(rendered["headings"])
    assert checker.table_count == len(rendered["table_shapes"])
    assert checker.cells_count == sum((rows + 1)*cols for rows, cols in rendered["table_shapes"])
    visible = basis.plaintext(document)
    for unit in rendered["required_units"]:
        assert unit in visible, "Missing report text: " + unit[:120]
    for target in checker.hrefs:
        if target.startswith("#"):
            assert target[1:] in checker.ids, target
        elif urlsplit(target).scheme:
            assert urlsplit(target).scheme == "https", target
        else:
            local_file(target)
    assert not re.search(r"@import|url\s*\(|<script", document, flags=re.I)
    return document, {"status":"PASS", "source_readme_sha256":sha256(source.encode()).hexdigest(),
                      "html_sha256":sha256(document.encode()).hexdigest(),
                      "headings":checker.heading_count, "tables":checker.table_count,
                      "table_cells":checker.cells_count, "source_text_units_preserved":len(rendered["required_units"]),
                      "local_companion_links":len(local_targets),
                      "external_render_resources":0, "scripts":0,
                      "quality_assurance":"STRUCTURAL_AND_SOURCE_PRESERVATION_CHECKS", "visual_browser_check":"NOT_RUN"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true", help="explicitly generate the HTML")
    mode.add_argument("--check", action="store_true", help="read-only comparison; this is the default")
    args = parser.parse_args()
    document, summary = build()
    path = ROOT / NAME
    if args.write:
        assert not (ROOT / "SHA256SUMS").exists(), "A sealed study is read-only"
        path.write_bytes(document.encode())
    else:
        assert path.read_bytes() == document.encode(), "Report differs from deterministic build"
    print(json.dumps(summary, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
