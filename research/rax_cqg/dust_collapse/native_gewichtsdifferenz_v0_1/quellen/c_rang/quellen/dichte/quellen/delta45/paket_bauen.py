#!/usr/bin/env python3
"""Deterministic archive builder; this command does not claim a scientific replay."""
import argparse,hashlib,zipfile
from pathlib import Path

ROOT=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--output',type=Path,required=True)
a=p.parse_args()
out=a.output.resolve()
assert not out.exists() and not out.is_relative_to(ROOT)
entries={}
for line in (ROOT/'SHA256SUMS').read_text().splitlines():
    h,path=line.split('  ',1)
    assert not Path(path).is_absolute() and '..' not in Path(path).parts and path not in entries
    entries[path]=h
actual={v.relative_to(ROOT).as_posix():v for v in ROOT.rglob('*') if v.is_file()}
assert set(actual)==set(entries)|{'SHA256SUMS'}
for path,h in entries.items():assert hashlib.sha256(actual[path].read_bytes()).hexdigest()==h,path
out.parent.mkdir(parents=True,exist_ok=True)
with zipfile.ZipFile(out,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for path,f in sorted(actual.items()):
        assert not f.is_symlink()
        info=zipfile.ZipInfo(ROOT.name+'/'+path,(2026,12,9,0,0,0))
        info.compress_type=zipfile.ZIP_DEFLATED
        info.external_attr=0o100644<<16
        z.writestr(info,f.read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
with zipfile.ZipFile(out) as z:
    assert z.testzip() is None
    assert set(z.namelist())=={ROOT.name+'/'+p for p in actual}
    for path,f in actual.items():assert z.read(ROOT.name+'/'+path)==f.read_bytes(),path
print('ARCHIVE_VERIFIED',len(actual),out.stat().st_size,hashlib.sha256(out.read_bytes()).hexdigest())
