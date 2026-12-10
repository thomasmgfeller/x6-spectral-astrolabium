#!/usr/bin/env python3
"""Read-only audit of the eleven original CST-DUST reproduction archives.

Only byte-identical originals satisfy the contract; no archives are repacked.
Requires Python >= 3.10 and the Python standard library.
"""
import argparse
import hashlib
import json
import pathlib
import sys

MANIFEST = pathlib.Path(__file__).with_name("ARTIFACTS.json")


def audit(manifest_path, archive_dir):
    manifest = json.loads(pathlib.Path(manifest_path).read_text(encoding="utf-8"))
    assets = manifest["assets"]
    if len(assets) != 11 or manifest.get("counts", {}).get("studies") != 11:
        raise ValueError("Expected exactly 11 registered source studies")
    rows = []
    seen = set()
    for item in assets:
        name = item["original_archive_filename"]
        if (pathlib.Path(name).name != name or name in seen or
                not name.endswith(".zip")):
            raise ValueError("Invalid or duplicate archive filename: " + name)
        seen.add(name)
        expected_size = item["original_archive_size_bytes"]
        expected_sha = item["original_archive_sha256"]
        if not isinstance(expected_size, int) or expected_size < 0:
            raise ValueError("Invalid expected size")
        if not isinstance(expected_sha, str) or len(expected_sha) != 64 or any(
                c not in "0123456789abcdef" for c in expected_sha):
            raise ValueError("Invalid expected SHA-256")
        path = pathlib.Path(archive_dir) / name
        row = {"slug": item["slug"], "filename": name,
               "expected_size_bytes": expected_size, "expected_sha256": expected_sha}
        if not path.is_file():
            row["status"] = "MISSING"
        elif path.is_symlink():
            row["status"] = "REJECT_SYMLINK"
        else:
            digest = hashlib.sha256()
            with path.open("rb") as source:
                for chunk in iter(lambda: source.read(1024 * 1024), b""):
                    digest.update(chunk)
            row["observed_size_bytes"] = path.stat().st_size
            row["observed_sha256"] = digest.hexdigest()
            row["status"] = ("PASS" if row["observed_size_bytes"] == expected_size
                             and row["observed_sha256"] == expected_sha
                             else "MISMATCH")
        rows.append(row)
    return {"schema": "cst-dust-original-archive-audit/1",
            "scope": "local_original_archives_only",
            "archive_dir": str(pathlib.Path(archive_dir)),
            "checked": len(rows),
            "pass": sum(row["status"] == "PASS" for row in rows),
            "complete": all(row["status"] == "PASS" for row in rows),
            "items": rows,
            "note": "This does not verify release uploads, remote downloads, Zenodo or a DOI."}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive_dir", type=pathlib.Path)
    parser.add_argument("--manifest", type=pathlib.Path, default=MANIFEST)
    parser.add_argument("--output", type=pathlib.Path)
    args = parser.parse_args(argv)
    result = audit(args.manifest, args.archive_dir)
    output = json.dumps(result, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(output, encoding="utf-8")
    else:
        sys.stdout.write(output)
    return 0 if result["complete"] else 1


if __name__ == "__main__":
    sys.exit(main())
