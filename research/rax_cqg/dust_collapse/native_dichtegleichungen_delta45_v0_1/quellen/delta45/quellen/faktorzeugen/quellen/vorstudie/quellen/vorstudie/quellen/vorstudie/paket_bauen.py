"""Assemble/check the deterministic archive of the already sealed study.

A complete existing SHA256SUMS and Validierung.json are required. The default
and --check compare an existing archive without writing. --write explicitly
creates the archive outside the study root. This tool never creates a manifest.
"""
from __future__ import annotations

import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import sys
import zipfile

if not __debug__:
    raise RuntimeError("Active assertions are required; do not use Python -O.")
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
PREFIX = "native_randantwort_blocknorm_v0_1/"
NAME = "CST_DUST_Randantwort_Blocknorm_Pruefpaket.zip"
ENTRY_TIME = (2026, 12, 9, 8, 0, 0)


def archive_bytes():
    assert (ROOT / "Validierung.json").is_file()
    assert (ROOT / "SHA256SUMS").is_file(), "Seal the complete study before packaging"
    # The shared manifest checker verifies all bytes and exact file membership.
    from alles_pruefen import manifest_check
    manifest, files = manifest_check()
    contents = dict(files)
    assert "SHA256SUMS" not in contents
    contents["SHA256SUMS"] = manifest
    stream = BytesIO()
    with zipfile.ZipFile(stream, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name, data in sorted(contents.items()):
            relative = Path(name)
            assert not relative.is_absolute() and ".." not in relative.parts
            info = zipfile.ZipInfo(PREFIX+name, date_time=ENTRY_TIME)
            info.create_system = 3
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    raw = stream.getvalue()
    with zipfile.ZipFile(BytesIO(raw)) as archive:
        assert archive.testzip() is None
        assert len(archive.infolist()) == len(contents)
        assert len(set(archive.namelist())) == len(contents)
        assert set(archive.namelist()) == {PREFIX+name for name in contents}
        for name, data in contents.items():
            assert archive.read(PREFIX+name) == data
    return raw, len(contents)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT.parent / NAME)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true", help="explicitly create the archive")
    mode.add_argument("--check", action="store_true", help="read-only archive comparison; this is the default")
    args = parser.parse_args()
    output = args.output.resolve()
    assert ROOT not in output.parents and output != ROOT, "Archive must remain outside sealed study"
    raw, members = archive_bytes()
    if args.write:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_bytes(raw)
    else:
        assert output.read_bytes() == raw, "Archive differs from deterministic assembly"
    print(json.dumps({"file":output.name, "bytes":len(raw), "sha256":sha256(raw).hexdigest(),
                      "members":members, "prefix":PREFIX, "membership_and_bytes":"PASS",
                      "mode":"WRITE" if args.write else "READ_ONLY_CHECK"}, sort_keys=True))


if __name__ == "__main__":
    main()
