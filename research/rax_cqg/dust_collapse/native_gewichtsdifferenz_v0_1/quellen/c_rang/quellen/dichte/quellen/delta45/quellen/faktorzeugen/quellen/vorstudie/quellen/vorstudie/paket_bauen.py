"""Seal and package the study, without claiming a completed scientific replay."""
from __future__ import annotations
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys
import zipfile

if not __debug__:
    raise RuntimeError('Active assertions are required.')
sys.dont_write_bytecode=True
from alles_pruefen import ROOT,encoded,files,manifest_check,reference


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--seal',action='store_true');parser.add_argument('--output',type=Path);args=parser.parse_args()
    if args.seal:
        assert not (ROOT/'SHA256SUMS').exists(),'The study is already sealed'
        assert (ROOT/'Validierung.json').read_bytes()==encoded(reference()),'Reference must match before sealing'
        manifest=''.join(sha256(raw).hexdigest()+'  '+name+'\n' for name,raw in files().items())
        (ROOT/'SHA256SUMS').write_text(manifest)
    manifest,values=manifest_check();values['SHA256SUMS']=manifest
    result={'package_status':'SEALED_BYTES_VERIFIED','package_files':len(values),
       'manifest_entries':len(values)-1,'manifest_sha256':sha256(manifest).hexdigest(),
       'full_scientific_replay':'NOT_RUN_BY_THIS_COMMAND'}
    if args.output:
        output=args.output.resolve();assert not output.is_relative_to(ROOT),'ZIP must be outside the study'
        assert not output.exists(),'Do not overwrite an existing deliverable'
        output.parent.mkdir(parents=True,exist_ok=True)
        with zipfile.ZipFile(output,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
            for name,raw in sorted(values.items()):
                info=zipfile.ZipInfo(ROOT.name+'/'+name,date_time=(2026,12,9,0,0,0))
                info.compress_type=zipfile.ZIP_DEFLATED;info.create_system=3;info.external_attr=0o100644<<16
                archive.writestr(info,raw,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
        with zipfile.ZipFile(output) as archive:
            expected={ROOT.name+'/'+name:raw for name,raw in values.items()}
            assert set(archive.namelist())==set(expected) and len(archive.namelist())==len(expected)
            assert archive.testzip() is None
            for name,raw in expected.items():assert archive.read(name)==raw,name
        result.update(zip_bytes=output.stat().st_size,zip_sha256=sha256(output.read_bytes()).hexdigest(),zip=str(output))
    print(json.dumps(result,sort_keys=True))


if __name__=='__main__':main()
