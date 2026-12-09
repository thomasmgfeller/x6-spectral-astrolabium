"""Build a deterministic ZIP of an already sealed, manifest-checked study.

This assembly command does not execute a scientific replay.
"""
from __future__ import annotations
import argparse
from hashlib import sha256
import json
from pathlib import Path
import stat
import sys
import zipfile
sys.dont_write_bytecode=True
from alles_pruefen import ROOT,manifest_check


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();output=args.output.resolve()
    assert output!=ROOT and ROOT not in output.parents,'ZIP must be outside the sealed study'
    assert not output.exists(),'Refuse to overwrite an existing delivery ZIP'
    manifest,values=manifest_check();values['SHA256SUMS']=manifest
    output.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(output,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
        for name,raw in sorted(values.items()):
            info=zipfile.ZipInfo(ROOT.name+'/'+name,date_time=(2026,12,9,0,0,0))
            info.create_system=3;info.external_attr=(stat.S_IFREG|0o644)<<16
            info.compress_type=zipfile.ZIP_DEFLATED
            archive.writestr(info,raw,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    with zipfile.ZipFile(output) as archive:
        assert archive.testzip() is None
        assert set(archive.namelist())=={ROOT.name+'/'+name for name in values}
        for name,raw in values.items():assert archive.read(ROOT.name+'/'+name)==raw
    print(json.dumps({'assembly':'DETERMINISTIC_ZIP_CREATED','scientific_replay':'NOT_RUN_BY_THIS_COMMAND',
                      'files':len(values),'zip_bytes':output.stat().st_size,
                      'zip_sha256':sha256(output.read_bytes()).hexdigest(),
                      'manifest_sha256':sha256(manifest).hexdigest()},sort_keys=True))


if __name__=='__main__':main()
