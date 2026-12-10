#!/usr/bin/env python3
"""Deterministic compact publication ZIP; NEVER include original nested research archives."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import zipfile

ROOT = Path(__file__).resolve().parent
STAMP = (2026, 12, 10, 12, 0, 0)
PREFIX = "CST_DUST_Research_Series_v0_1"
MAX_TOTAL = 10_000_000

def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def build(output: Path, sha_file: Path) -> dict:
    manifest = json.loads((ROOT / "ARTIFACTS.json").read_text(encoding="utf-8"))
    assert manifest["schema"] == "cst-dust-research-series-manifest/1"
    studies = manifest["assets"]
    assert len(studies) == manifest["counts"]["studies"] == 11
    assert manifest["physical_status"]["p3"] == "HOLD"
    attached = sum(s["original_archive_publication_status"] == "PUBLIC_DOWNLOAD_VERIFIED" for s in studies)
    assert attached == manifest["counts"]["source_archives_publicly_attached"]
    assert len({x["slug"] for x in studies}) == 11

    for study in studies:
        rel = PurePosixPath(study["report_path"])
        assert not rel.is_absolute() and ".." not in rel.parts and rel.suffix == ".html"
        report = ROOT.joinpath(*rel.parts)
        assert report.is_file() and report.resolve().is_relative_to(ROOT.resolve())
        assert digest(report.read_bytes()) == study["report_sha256"], rel
        assert re.fullmatch("[0-9a-f]{64}", study["original_archive_sha256"])
        assert study["original_archive_size_bytes"] > 0
        assert study["original_archive_publication_status"] in {"PENDING_UPLOAD", "PUBLIC_DOWNLOAD_VERIFIED"}
        assert not (ROOT / study["original_archive_filename"]).exists()

    source = sorted(p for p in ROOT.rglob("*") if p.is_file() and "__pycache__" not in p.parts)
    assert len(source) >= 32 and all(p.suffix.lower() in {".html", ".md", ".json", ".py"} for p in source)
    total = sum(p.stat().st_size for p in source)
    assert total < MAX_TOTAL, total
    assert not output.resolve().is_relative_to(ROOT.resolve())
    assert not sha_file.resolve().is_relative_to(ROOT.resolve())

    output.parent.mkdir(parents=True, exist_ok=True)
    sha_file.parent.mkdir(parents=True, exist_ok=True)
    files = {}
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as out:
        for path in source:
            rel = path.relative_to(ROOT).as_posix()
            payload = path.read_bytes()
            files[rel] = digest(payload)
            info = zipfile.ZipInfo(f"{PREFIX}/{rel}", date_time=STAMP)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            out.writestr(info, payload, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
        record = {"schema": "cst-dust-compact-release/1", "source_file_sha256": files, "source_studies": len(studies), "original_archives_included": 0, "physical_p3": "HOLD"}
        info = zipfile.ZipInfo(f"{PREFIX}/COMPACT_ARCHIVE_MANIFEST.json", date_time=STAMP)
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o644 << 16
        out.writestr(info, (json.dumps(record, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8"), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)

    with zipfile.ZipFile(output) as incoming:
        assert incoming.testzip() is None
        assert len(incoming.namelist()) == len(files) + 1
        for rel, expected in files.items():
            assert digest(incoming.read(f"{PREFIX}/{rel}")) == expected

    result = {"status": "PASS", "source_studies": 11, "packed_source_files": len(files), "archive_size_bytes": output.stat().st_size, "archive_sha256": digest(output.read_bytes()), "original_archive_assets_pending": len(studies) - attached}
    sha_file.write_text(f'{result["archive_sha256"]}  {output.name}\n', encoding="ascii")
    return result

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--sha256-file", type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(build(args.output, args.sha256_file), sort_keys=True))
