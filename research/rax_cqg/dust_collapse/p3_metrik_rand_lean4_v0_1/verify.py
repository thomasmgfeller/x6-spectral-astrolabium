# SPDX-License-Identifier: Apache-2.0
"""Verify both sealed archives, the Lean sources and the data used in the proof."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import argparse
import base64
import gzip
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
STUDY = "X6_Metrik_Rand_1"
LEAN = "X6_Lean4_Rand"
DIGESTS = {
    STUDY: "682b9d8911f023abb44cbaa0badf32771335b9d6e8cfcc2a178357cd0250b33c",
    LEAN: "78eb65acfeae4083f046110d4e02c3fe8c98fdf699744193c6147cc4a3c27d2e",
}


def check(ok, name):
    if not ok:
        raise SystemExit(f"Verification failed for {name}")


def manifest(folder):
    seen = set()
    for row in (folder / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        digest, name = row.split("  ", 1)
        p = folder / name
        check(name not in seen and p.resolve().is_relative_to(folder.resolve()), name)
        seen.add(name)
        check(sha256(p.read_bytes()).hexdigest() == digest, name)
    return seen


def web_report(original, encoded):
    """The browser expands only the 92 proof entries. All other content is static."""
    start = original.index(b'<details class="proof"')
    end = original.rindex(b'</details>') + len(b'</details>')
    entries = original[start:end]
    check(entries.count(b'<details class="proof"') == 92, "proof count")
    check(gzip.decompress(base64.b64decode(encoded, validate=True)) == entries, "proof bytes")
    fallback = """<div id="proof-list"><p>Alle 92 Beweise stehen in der
<a href="X6_Lean4_Rand_Pruefpaket.zip" download>Offline-Ausgabe im Prüfpaket</a>
und in den <a href="lean/X6/">Lean-Quellen</a>. Die Webansicht benötigt
JavaScript und einen Browser mit Unterstützung für die Gzip-Dekompression.</p></div>
<script type="application/octet-stream" id="proof-data">""".encode() + encoded + b"</script>"
    loader = b"""async function loadProofs(){
  const query=document.querySelector('#query'),clear=document.querySelector('#clear');
  query.disabled=clear.disabled=true;
  try {
    const encoded=document.getElementById('proof-data').textContent;
    const bytes=Uint8Array.from(atob(encoded),ch=>ch.charCodeAt(0));
    const stream=new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'));
    const html=await new Response(stream).text();
    const template=document.createElement('template');
    template.innerHTML=html;
    if(template.content.querySelectorAll('details.proof').length!==92)return;
    document.getElementById('proof-list').replaceChildren(template.content);
    query.disabled=clear.disabled=false;
  } catch { return }
"""
    tail = original[end:].replace(b'<script>', b'<script>'+loader, 1)
    tail = tail.replace(b'</script>', b'}\nloadProofs();\n</script>', 1)
    return original[:start] + fallback + tail


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--full", action="store_true", help="also regenerate both simulations and check the display")
    cli.add_argument("--lean", action="store_true", help="also compile and audit with installed Lean and Mathlib")
    args = cli.parse_args()
    published = manifest(ROOT)
    with TemporaryDirectory() as temp:
        for stem, expected in DIGESTS.items():
            archive = ROOT / (stem + "_Pruefpaket.zip")
            check(archive.name in published and sha256(archive.read_bytes()).hexdigest() == expected, stem)
            with ZipFile(archive) as z:
                z.extractall(temp)
            work = Path(temp) / stem
            names = manifest(work)
            check(len(names) == (40 if stem == LEAN else 29), stem)
            copies = [stem + ".html"]
            if stem == LEAN:
                copies.extend(f for f in names if f.endswith(".lean") or
                              f in {"lean-toolchain", "lakefile.toml", "Axiome.txt", "Prueflauf.txt"})
            else:
                copies.append("Bericht.md")
            for name in copies:
                rel = name if name.endswith((".html", ".md")) else "lean/" + name
                published_bytes = (ROOT/rel).read_bytes()
                original = (work/name).read_bytes()
                if name == LEAN + ".html":
                    marker = b'id="proof-data">'
                    data = published_bytes.split(marker, 1)[1].split(b"</script>", 1)[0]
                    original = web_report(original, data)
                check(rel in published and published_bytes == original, name)
        source = Path(temp) / STUDY
        proofs = Path(temp) / LEAN
        for p in (proofs / "Data").iterdir():
            name = "SHA256SUMS" if p.name == "Original_SHA256SUMS" else p.name
            check(p.read_bytes() == (source/name).read_bytes(), name)
        old = ROOT.parent / "p3_emergente_metrik_bd_randterme_v0_1" / "X6_Metrikpruefung_Pruefpaket.zip"
        if old.exists():
            check(old.read_bytes() == (source/"Vorstudie_528.zip").read_bytes(), "#528")
        print("PASS · Archives, manifests, data and published copies", flush=True)
        def run(path, *cmd):
            subprocess.run([sys.executable, "-B", *cmd], cwd=path, check=True)
        run(proofs, "export.py")
        if args.full:
            run(source, "verify.py", "--full", "--node")
        if args.lean:
            run(proofs, "verify.py")


if __name__ == "__main__":
    main()
