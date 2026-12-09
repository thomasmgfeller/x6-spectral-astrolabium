"""Assemble a deterministic archive of the complete verified study.

--write-manifest is a separate initial assembly operation. A normal run checks
the existing complete manifest before creating an archive outside this folder.
The archive format and entry time are fixed for reproducible delivery.
"""
from __future__ import annotations

import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys
import zipfile

if not __debug__:raise RuntimeError('Active assertions are required.')
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parent
from alles_pruefen import files,manifest_check


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-manifest',action='store_true')
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args(); output=args.output.resolve()
    assert ROOT not in output.parents and output!=ROOT,'Write delivery archive outside sealed study'
    assert (ROOT/'Validierung.json').is_file()
    if args.write_manifest:
        assert not (ROOT/'SHA256SUMS').exists(),'Manifest already exists'
        raw=''.join(sha256(data).hexdigest()+'  '+name+'\n' for name,data in files().items())
        (ROOT/'SHA256SUMS').write_text(raw,encoding='utf-8')
    manifest,contents=manifest_check(); contents['SHA256SUMS']=manifest
    output.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(output,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for name,data in sorted(contents.items()):
            info=zipfile.ZipInfo('native_fruehe_randkovektoren_v0_1/'+name,date_time=(2026,12,8,12,0,0))
            info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16
            z.writestr(info,data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    with zipfile.ZipFile(output) as z:
        assert z.testzip() is None
        assert len(z.infolist())==len(contents)
        assert len(set(z.namelist()))==len(z.infolist())
        for name,data in contents.items():assert z.read('native_fruehe_randkovektoren_v0_1/'+name)==data
    raw=output.read_bytes()
    print(json.dumps({'file':output.name,'bytes':len(raw),'sha256':sha256(raw).hexdigest(),
                      'members':len(contents),'membership_and_bytes':'PASS'},sort_keys=True))


if __name__=='__main__':main()
