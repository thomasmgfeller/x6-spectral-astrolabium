#!/usr/bin/env python3
"""Build and statically check the self-contained German HTML report.

Only the Python standard library is used.  This deliberately limited Markdown
renderer supports the constructs in README.md and rejects inconsistent tables.
It preserves every source paragraph, list item, heading, code block and table cell.
"""

from __future__ import annotations

import argparse
import hashlib
import html
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import urlsplit
import re
import unicodedata


ROOT = Path(__file__).resolve().parent
PIN = "e02a0df9b43ae70808d640923b0e4f65336d8b6c"
REPOSITORY = "thomasmgfeller/x6-spectral-astrolabium"
KERNEL_FAILURE = "FAIL_GEOMETRIC_KERNEL_IDENTIFICATION"
REPORT = ROOT / "CST_DUST_Native_Mehrgeburtskonsistenz.html"
INLINE = re.compile(r"(`[^`]+`|\*\*.+?\*\*|\[[^\]]+\]\([^\s)]+\))")
LINK = re.compile(r"\[([^\]]+)\]\(([^\s)]+)\)")


CSS = r"""
:root { color-scheme: light; --ink:#193138; --muted:#52666c; --line:#d9e2e4;
  --paper:#fff; --wash:#f1f5f5; --teal:#176d73; --navy:#173b45; --amber:#946218;
  --red:#8e353b; --green:#276845; }
* { box-sizing:border-box; }
html { scroll-behavior:auto; }
body { margin:0; background:var(--wash); color:var(--ink);
  font:18px/1.68 system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;
  text-rendering:optimizeLegibility; }
.page { max-width:1120px; margin:0 auto; padding:28px 36px 44px; }
.skip { position:absolute; left:12px; top:-100px; padding:8px 14px; background:#fff;
  border:2px solid var(--teal); z-index:10; }
.skip:focus { top:12px; }
a { color:#095c76; text-decoration-thickness:1px; text-underline-offset:3px;
  overflow-wrap:anywhere; }
a:focus-visible { outline:3px solid #d19a31; outline-offset:4px; border-radius:2px; }
.masthead { background:var(--navy); color:#fff; border-radius:18px 18px 0 0;
  padding:34px 38px 28px; }
.eyebrow { margin:0 0 12px; font-size:13px; font-weight:700; letter-spacing:.12em;
  text-transform:uppercase; color:#b8dbde; }
h1 { margin:0; font-size:clamp(27px,4.5vw,43px); line-height:1.19; font-weight:720;
  letter-spacing:-.02em; max-width:24ch; }
.edition { margin:18px 0 0; color:#d6e4e7; font-size:16px; }
.status { display:grid; grid-template-columns:1fr 1.65fr .75fr; gap:1px;
  background:var(--line); border:1px solid var(--line); border-top:0; }
.status-card { margin:0; min-width:0; background:#fff; padding:17px 20px; }
.status-label { display:block; color:var(--muted); font-size:13px; font-weight:650;
  letter-spacing:.015em; margin-bottom:5px; }
.status-value { display:block; font-weight:760; font-size:20px; line-height:1.3; }
.pass { color:var(--green); } .excluded { color:var(--red); } .hold { color:var(--amber); }
.status-code { display:block; margin-top:5px; font:12px/1.5 ui-monospace,SFMono-Regular,
  Consolas,monospace; overflow-wrap:anywhere; color:var(--muted); }
.condition { margin:0; padding:17px 25px; background:#fff7e8; border:1px solid var(--line);
  border-top:0; color:#6f4b15; font-size:16px; line-height:1.6; }
.contents { margin:0; border:1px solid var(--line); border-top:0;
  background:#f8fbfb; padding:20px 30px; }
.contents-title { margin:0 0 8px; font-size:14px; font-weight:750; color:var(--muted); }
.contents ol { margin:0; padding:0; display:grid; grid-template-columns:1fr 1fr;
  column-gap:28px; row-gap:5px; list-style:none; }
.contents a { display:block; padding:4px 0; font-size:15px; line-height:1.5;
  text-decoration:none; }
.contents a:hover { text-decoration:underline; }
main { background:var(--paper); border:1px solid var(--line); border-top:0;
  border-radius:0 0 18px 18px; padding:24px 38px 34px; }
article { max-width:88ch; margin:auto; }
.intro { font-size:19px; }
.intro p:first-child { margin-top:0; }
section { min-width:0; margin-top:36px; padding-top:12px; border-top:1px solid var(--line); }
h2 { font-size:26px; line-height:1.28; margin:9px 0 18px; letter-spacing:-.015em;
  color:var(--navy); scroll-margin-top:18px; }
h3 { font-size:21px; line-height:1.35; margin:27px 0 12px; color:var(--navy); }
p { margin:0 0 18px; overflow-wrap:anywhere; }
strong { font-weight:720; }
ul { padding-left:1.35em; margin:0 0 24px; }
li { margin:8px 0; }
code { font:0.86em/1.55 ui-monospace,SFMono-Regular,Consolas,"Liberation Mono",monospace;
  background:#eff3f4; border-radius:4px; padding:.11em .28em; overflow-wrap:anywhere; }
pre { background:#18343c; color:#f0f7f8; padding:18px 22px; border-radius:8px;
  overflow:auto; font-size:16px; margin:23px 0; }
pre code { background:transparent; padding:0; border:0; color:inherit; white-space:pre; }
.table-wrap:focus-visible { outline:3px solid #d19a31; outline-offset:4px; }
.table-wrap { width:100%; margin:25px 0; overflow-x:auto;
  border:1px solid var(--line); border-radius:9px; }
table.wide { min-width:860px; }
table { width:100%; border-collapse:collapse; font-size:15.5px; line-height:1.52; }
thead { background:#eaf1f2; }
th { text-align:left; color:var(--navy); font-weight:730; }
th,td { padding:12px 14px; border-bottom:1px solid var(--line); vertical-align:top;
  overflow-wrap:anywhere; }
tbody tr:nth-child(even) { background:#f8fafb; }
tbody tr:last-child td { border-bottom:0; }
.right { text-align:right; } .center { text-align:center; }
.sources li { margin:13px 0; }
.sources a::after { content:attr(href); display:block; color:var(--muted);
  font-size:13px; line-height:1.5; font-weight:400; margin:3px 0 8px;
  overflow-wrap:anywhere; word-break:break-word; }
.footer { text-align:center; color:var(--muted); font-size:13px; margin:20px 0 0; }
@media(max-width:760px) {
  body { font-size:17px; } .page { padding:10px 10px 28px; }
  .masthead { padding:26px 23px; } main { padding:23px 22px 28px; }
  .contents { padding:18px 22px; } .contents ol { grid-template-columns:1fr; }
  .status { grid-template-columns:minmax(0,1fr) minmax(0,1fr); } .status-card:last-child { grid-column:1/-1; }
  .status-card { padding:13px 17px; } .status-value { font-size:18px; }
  h2 { font-size:24px; } .intro { font-size:18px; }
  table { font-size:14.5px; min-width:530px; } th,td { padding:10px 11px; }
}
@media print {
  @page { size:A4; margin:17mm 15mm; }
  body { background:#fff; font-size:10.5pt; line-height:1.5; color:#14272b; }
  .page { max-width:none; margin:0; padding:0; }
  .masthead { background:#fff; color:#193138; padding:0 0 14pt; border-radius:0;
    border-bottom:2pt solid #173b45; }
  .eyebrow,.edition { color:#52666c; } h1 { font-size:25pt; max-width:none; }
  .status { margin:10pt 0; } .status-card { padding:9pt; }
  .status-value { font-size:13pt; } .status-label { font-size:9pt; }
  .status-code { font-size:8pt; } .contents { display:none; }
  main { border:0; padding:4pt 0 0; } article { max-width:none; }
  .intro { font-size:11pt; } section { margin-top:19pt; padding-top:8pt; }
  h2 { font-size:16pt; break-after:avoid; } h3 { break-after:avoid; }
  p,li { orphans:3; widows:3; } .table-wrap { overflow:visible; border-radius:0;
    margin:14pt 0; break-inside:avoid; }
  table, table.wide { min-width:0; font-size:9pt; line-height:1.4; } th,td { padding:6pt; }
  thead { display:table-header-group; } tr { break-inside:avoid; }
  pre { white-space:pre-wrap; background:#eff3f4; color:#193138; font-size:10pt; }
  .sources a::after { font-size:8pt; } .skip { display:none; }
}
"""


def inline(text: str) -> str:
    pieces = []
    cursor = 0
    for match in INLINE.finditer(text):
        pieces.append(html.escape(text[cursor:match.start()]))
        token = match.group(0)
        if token.startswith("`"):
            pieces.append("<code>" + html.escape(token[1:-1]) + "</code>")
        elif token.startswith("**"):
            pieces.append("<strong>" + inline(token[2:-2]) + "</strong>")
        else:
            link = LINK.fullmatch(token)
            assert link is not None
            label, url = link.groups()
            if not url.startswith(("https://", "http://", "#")):
                raise ValueError(f"Unsupported link target: {url}")
            pieces.append('<a href="' + html.escape(url, quote=True) + '">' + inline(label) + "</a>")
        cursor = match.end()
    pieces.append(html.escape(text[cursor:]))
    return "".join(pieces)


def slug(text: str) -> str:
    value = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", value).strip("-")


def cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def table_separator(line: str) -> bool:
    return line.strip().startswith("|") and all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells(line))


class PlainText(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in {"style", "script"}:
            self.skip += 1
        if tag in {"p", "li", "td", "th", "h1", "h2", "h3", "pre", "section"}:
            self.parts.append(" ")

    def handle_endtag(self, tag):
        if tag in {"style", "script"}:
            self.skip -= 1
        if tag in {"p", "li", "td", "th", "h1", "h2", "h3", "pre", "section"}:
            self.parts.append(" ")

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def plaintext(markup: str) -> str:
    parser = PlainText()
    parser.feed(markup)
    return " ".join("".join(parser.parts).split())


def render_markdown(source: str) -> dict:
    lines = source.splitlines()
    result: list[str] = ['<div class="intro">']
    headings: list[tuple[int, str, str]] = []
    required_units: list[str] = []
    table_shapes: list[tuple[int, int]] = []
    section_open = False
    intro_open = True
    title = None
    current_section = "Bericht"
    index = 0
    while index < len(lines):
        line = lines[index]
        if not line.strip():
            index += 1
            continue
        heading = re.fullmatch(r"(#{1,3})\s+(.+)", line)
        if heading:
            level, text = len(heading[1]), heading[2]
            identifier = slug(text)
            headings.append((level, text, identifier))
            required_units.append(plaintext(inline(text)))
            if level == 1:
                if title is not None:
                    raise ValueError("Only one report title is supported")
                title = text
            else:
                if level == 2:
                    if intro_open:
                        result.append("</div>")
                        intro_open = False
                    if section_open:
                        result.append("</section>")
                    current_section = text
                    section_class = ' class="sources"' if text in {"Quellen", "Primärquellen", "Primärquellen und Herkunft"} else ""
                    result.append(f'<section{section_class} aria-labelledby="{identifier}">')
                    section_open = True
                result.append(f'<h{level} id="{identifier}">{inline(text)}</h{level}>')
            index += 1
            continue
        if line.startswith("```"):
            language = line[3:].strip()
            code_lines = []
            index += 1
            while index < len(lines) and not lines[index].startswith("```"):
                code_lines.append(lines[index])
                index += 1
            if index == len(lines):
                raise ValueError("Unterminated code block")
            code = "\n".join(code_lines)
            required_units.append(" ".join(code.split()))
            result.append('<pre><code' + (f' class="language-{html.escape(language, quote=True)}"' if language else "")
                          + ">" + html.escape(code) + "</code></pre>")
            index += 1
            continue
        if line.strip().startswith("|") and index + 1 < len(lines) and table_separator(lines[index + 1]):
            header = cells(line)
            separators = cells(lines[index + 1])
            if len(header) != len(separators):
                raise ValueError("Inconsistent table header")
            alignments = ["center" if cell.startswith(":") and cell.endswith(":") else
                          "right" if cell.endswith(":") else "" for cell in separators]
            rows = []
            index += 2
            while index < len(lines) and lines[index].strip().startswith("|"):
                row = cells(lines[index])
                if len(row) != len(header):
                    raise ValueError("Inconsistent table row")
                rows.append(row)
                index += 1
            table_shapes.append((len(rows), len(header)))
            result.append('<div class="table-wrap" role="group" tabindex="0" aria-label="Tabelle zu '
                          + html.escape(current_section, quote=True)
                          + ('"><table class="wide"><thead><tr>' if len(header) > 5
                             else '"><table><thead><tr>'))
            for value, alignment in zip(header, alignments):
                required_units.append(plaintext(inline(value)))
                extra = f' class="{alignment}"' if alignment else ""
                result.append(f'<th scope="col"{extra}>{inline(value)}</th>')
            result.append("</tr></thead><tbody>")
            for row in rows:
                result.append("<tr>")
                for value, alignment in zip(row, alignments):
                    required_units.append(plaintext(inline(value)))
                    extra = f' class="{alignment}"' if alignment else ""
                    result.append(f"<td{extra}>{inline(value)}</td>")
                result.append("</tr>")
            result.append("</tbody></table></div>")
            continue
        if line.startswith("- "):
            result.append("<ul>")
            while index < len(lines) and lines[index].startswith("- "):
                value = lines[index][2:]
                required_units.append(plaintext(inline(value)))
                result.append("<li>" + inline(value) + "</li>")
                index += 1
            result.append("</ul>")
            continue
        paragraph = []
        while index < len(lines) and lines[index].strip():
            candidate = lines[index]
            if candidate.startswith(("#", "```", "- ", "|")):
                break
            paragraph.append(candidate.strip())
            index += 1
        if not paragraph:
            raise ValueError(f"Unsupported Markdown block at line {index + 1}")
        text = " ".join(paragraph)
        required_units.append(plaintext(inline(text)))
        result.append("<p>" + inline(text) + "</p>")
    if intro_open:
        result.append("</div>")
    if section_open:
        result.append("</section>")
    if title is None:
        raise ValueError("No report title")
    return {"title": title, "body": "\n".join(result), "headings": headings,
            "required_units": required_units, "table_shapes": table_shapes}


class StructureCheck(HTMLParser):
    VOID = {"meta", "link", "br", "hr", "img", "input", "area", "base", "col", "embed", "param", "source", "track", "wbr"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[str] = []
        self.ids: set[str] = set()
        self.hrefs: list[str] = []
        self.heading_count = 0
        self.table_count = 0
        self.cells_count = 0

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if tag in {"script", "iframe", "object", "embed", "link", "img", "video", "audio"}:
            raise AssertionError(f"Unexpected external/active resource element: {tag}")
        if "src" in attrs or any(key.startswith("on") for key in attrs):
            raise AssertionError("Active resource or event handler")
        if "id" in attrs:
            if attrs["id"] in self.ids:
                raise AssertionError("Duplicate element id")
            self.ids.add(attrs["id"])
        if tag == "a":
            self.hrefs.append(attrs.get("href", ""))
        if tag in {"h1", "h2", "h3"}:
            self.heading_count += 1
        if tag == "table":
            self.table_count += 1
        if tag in {"th", "td"}:
            self.cells_count += 1
        if tag not in self.VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in self.VOID:
            raise AssertionError("Unexpected closing void element")
        if not self.stack or self.stack.pop() != tag:
            raise AssertionError(f"Unbalanced HTML at closing {tag}")


def build() -> tuple[str, dict]:
    markdown = (ROOT / "README.md").read_text(encoding="utf-8")
    # Render the full README against the four completed audit registers.
    # A successful reproduction must preserve the failed kernel identification.
    registers = {
        "order": json.loads((ROOT / "audit_ordnung/Ordnungsregister.json").read_text(encoding="utf-8")),
        "variation": json.loads((ROOT / "audit_variation/Variationsregister.json").read_text(encoding="utf-8")),
        "differences": json.loads((ROOT / "Differenzenregister.json").read_text(encoding="utf-8")),
        "boundary": json.loads((ROOT / "audit_rand/Randregister.json").read_text(encoding="utf-8")),
    }
    expected_statuses = {
        "order": "PASS", "variation": "PASS",
        "differences": "PASS_EXACT_RATIONAL_CONTROLS",
        "boundary": "PASS_BOUNDARY_MASKS_ORIENTATION_AND_CONDITIONAL_LOAD_IDENTITIES",
    }
    for name, data in registers.items():
        if data.get("execution_status", data.get("status")) != expected_statuses[name]:
            raise ValueError(f"Underlying {name} audit status requires report review")
        pin = data["provenance"]["source_commit"] if name == "variation" else data["source_commit"]
        if pin != PIN:
            raise ValueError(f"Underlying {name} source pin requires report review")
        if data["physical_material_transfer"] != "NOT_DERIVED":
            raise ValueError("Matter-transfer status wording requires review")
        if (data["P3"] != "HOLD" or data["pilot_radii"] != "8 NOT_RUN"
                or data["P3_checkpoints"] != "60 NOT_RUN"):
            raise ValueError("P3 status wording requires review")
    source_identity_statuses = {
        "order": registers["order"]["source_identity_status"],
        "variation": registers["variation"]["kernel_identification"]["status"],
        "differences": registers["differences"]["source_kernel_identity"],
        "boundary": registers["boundary"]["source_kernel_identification"],
    }
    if any(value != KERNEL_FAILURE for value in source_identity_statuses.values()):
        raise ValueError("The failed geometric kernel identification must remain explicit")
    if registers["boundary"]["algebra_status"] != "PASS":
        raise ValueError("Boundary algebra status requires report review")
    validation = {
        "execution_status": "PASS", "physical_matter_transfer": "NOT_DERIVED",
        "source_kernel_identification": KERNEL_FAILURE,
        "P3": "HOLD", "pilot_radii": "8 NOT_RUN", "P3_checkpoints": "60 NOT_RUN",
    }
    content = render_markdown(markdown)
    if "Mehrgeburtskonsistenz" not in content["title"]:
        raise ValueError("The report title must identify the native multi-birth consistency study")
    source_hash = hashlib.sha256(markdown.encode("utf-8")).hexdigest()
    toc = "\n".join(f'<li><a href="#{identifier}">{inline(text)}</a></li>'
                    for level, text, identifier in content["headings"] if level == 2)
    document = f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#173b45">
<meta name="description" content="Vollständiger CST-DUST-Prüfbericht zur nativen Mehrgeburtskonsistenz: getrennte Archiv- und BD-Kerne, exakte Wirkungsvariation, bedingter Fortsetzungsausschluss und offene physische Randpräparation.">
<meta name="source-readme-sha256" content="{source_hash}">
<title>{html.escape(content["title"])}</title>
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#bericht">Zum vollständigen Bericht</a>
<div class="page">
<header class="masthead">
<p class="eyebrow">X6 Spectral Astrolabium</p>
<h1>{inline(content["title"])}</h1>
<p class="edition">Prüfbericht · 8. Dezember 2026 · Exakte endliche Modellprüfung</p>
</header>
<div class="status" role="group" aria-label="Algebra, Quellenidentifikation und physikalischer P3-Status">
<p class="status-card"><span class="status-label">Algebra und Reproduktion</span><span class="status-value pass">PASS</span><span class="status-code">Bedingte Variation und exakte Gegenrechnungen bestanden.</span></p>
<p class="status-card"><span class="status-label">Quellenidentifikation</span><span class="status-value excluded">FAIL</span><span class="status-code">FAIL_GEOMETRIC_KERNEL_IDENTIFICATION</span><span class="status-code">Archivierte Paargewichte sind nicht der reine geometrische BD-Kernel.</span></p>
<p class="status-card"><span class="status-label">Physikalischer P3-Test</span><span class="status-value hold">HOLD</span><span class="status-code">8 Pilotradien und 60 Prüfpunkte: NOT_RUN.</span></p>
</div>
<p class="condition">Physischer Materietransfer: <strong>NOT_DERIVED</strong>. Der Fortsetzungsausschluss gilt unter dem benannten Vertrag einer unveränderten alten stationären Belegung mit weiterhin freien alten Gleichungen. Die beiden vollständigen Kernel und ihre Stationaritätsvoraussetzungen bleiben getrennt.</p>
<nav class="contents" aria-label="Inhaltsverzeichnis">
<p class="contents-title">Inhalt</p><ol>{toc}</ol>
</nav>
<main id="bericht"><article>
{content["body"]}
</article></main>
<p class="footer">CST-DUST · Native Mehrgeburtskonsistenz · 8. Dezember 2026</p>
</div>
</body>
</html>
'''
    checker = StructureCheck()
    checker.feed(document)
    checker.close()
    if checker.stack:
        raise AssertionError("Unclosed HTML elements")
    if checker.heading_count != len(content["headings"]):
        raise AssertionError("Heading count mismatch")
    if checker.table_count != len(content["table_shapes"]):
        raise AssertionError("Table count mismatch")
    expected_cells = sum((rows + 1) * columns for rows, columns in content["table_shapes"])
    if checker.cells_count != expected_cells:
        raise AssertionError("Table content mismatch")
    all_text = plaintext(document)
    for unit in content["required_units"]:
        if unit not in all_text:
            raise AssertionError(f"Missing source text: {unit[:100]}")
    source_urls = [url for _, url in LINK.findall(markdown)]
    if len(set(source_urls)) < 5:
        raise AssertionError("At least five distinct pinned primary-source links or internal references are required")
    for url in source_urls:
        if url.startswith("#"):
            continue
        parsed = urlsplit(url)
        parts = parsed.path.strip("/").split("/")
        if (parsed.scheme != "https" or parsed.netloc != "github.com"
                or len(parts) < 4 or "/".join(parts[:2]) != REPOSITORY
                or parts[2] not in {"blob", "tree", "commit"} or parts[3] != PIN
                or parsed.query):
            raise AssertionError(f"Primary source must use the exact declared repository commit: {url}")
    if any(url not in checker.hrefs for url in source_urls):
        raise AssertionError("Missing source URL")
    for target in checker.hrefs:
        if target.startswith("#") and target[1:] not in checker.ids:
            raise AssertionError(f"Broken internal link: {target}")
    if re.search(r"@import|url\s*\(", CSS, flags=re.I):
        raise AssertionError("Unexpected CSS external resource")
    summary = {
        "status": "PASS",
        "headings": checker.heading_count,
        "tables": checker.table_count,
        "table_cells": checker.cells_count,
        "source_text_units_preserved": len(content["required_units"]),
        "source_urls_preserved": len(source_urls),
        "distinct_source_urls": len(set(source_urls)),
        "source_commit": PIN,
        "external_rendering_resources": 0,
        "scripts": 0,
        "audit_registers_checked": len(registers),
        "source_readme_sha256": source_hash,
        "physical_matter_transfer": validation["physical_matter_transfer"],
        "source_kernel_identification": validation["source_kernel_identification"],
        "reproduction_status": validation["execution_status"],
        "P3": validation["P3"],
        "pilot_radii": validation["pilot_radii"],
        "P3_checkpoints": validation["P3_checkpoints"],
    }
    return document, summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Existing HTML must exactly match a fresh build; no write.")
    args = parser.parse_args(argv)
    document, summary = build()
    if args.check:
        if not REPORT.is_file() or REPORT.read_bytes() != document.encode("utf-8"):
            print(json.dumps({"status": "FAIL", "reason": "HTML_MISSING_OR_DIFFERS"}))
            return 1
    else:
        REPORT.write_bytes(document.encode("utf-8"))
    print(json.dumps(summary | {"mode": "check" if args.check else "build", "path": str(REPORT)},
                     ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
