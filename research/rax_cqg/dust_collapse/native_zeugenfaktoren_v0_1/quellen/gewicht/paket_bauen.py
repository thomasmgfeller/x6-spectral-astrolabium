#!/usr/bin/env python3
"""Create the immutable final manifest and a deterministic, self-contained ZIP."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    output = args.output.resolve()
    assert not output.is_relative_to(ROOT) and not output.exists()
    manifest = ROOT / 'SHA256SUMS'
    assert not manifest.exists(), 'package already frozen'
    required = ['README.md', 'CST_DUST_Stationaere_Gewichtsdifferenz.html', 'Wissenschaftliche_Validierung.json',
                'Anschlussvertrag.md', 'Integrationsregister.json', 'Planversiegelung.json',
                'Symbol_Erstversiegelung.json', 'Symbolversiegelung.json', 'Intervall_Erstversiegelung.json']
    assert all((ROOT / name).is_file() for name in required)
    members = sorted(p for p in ROOT.rglob('*') if p.is_file())
    assert all(not p.is_symlink() and '__pycache__' not in p.parts and p.suffix not in ('.pyc', '.pyo') for p in members)
    lines = [hashlib.sha256(p.read_bytes()).hexdigest() + '  ' + p.relative_to(ROOT).as_posix()
             for p in members]
    with manifest.open('x') as handle:
        handle.write('\n'.join(lines) + '\n')
    members = sorted(p for p in ROOT.rglob('*') if p.is_file())
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, 'x', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in members:
            name = ROOT.name + '/' + path.relative_to(ROOT).as_posix()
            info = zipfile.ZipInfo(name, date_time=(2026, 12, 10, 0, 0, 0))
            info.create_system = 3
            info.external_attr = (path.stat().st_mode & 0xFFFF) << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, path.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    with zipfile.ZipFile(output) as archive:
        assert archive.testzip() is None
        assert len(archive.namelist()) == len(members) == len(set(archive.namelist()))
        for path in members:
            assert archive.read(ROOT.name + '/' + path.relative_to(ROOT).as_posix()) == path.read_bytes()
    print(json.dumps({'execution_status': 'PASS', 'members': len(members),
                      'manifest_sha256': hashlib.sha256(manifest.read_bytes()).hexdigest(),
                      'zip_sha256': hashlib.sha256(output.read_bytes()).hexdigest(),
                      'zip_bytes': output.stat().st_size, 'output': str(output)}, sort_keys=True))


if __name__ == '__main__':
    main()
