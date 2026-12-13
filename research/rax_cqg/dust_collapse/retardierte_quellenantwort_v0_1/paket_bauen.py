"""Create a deterministic offline package and its complete SHA-256 inventory."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import json
import shutil

ROOT=Path(__file__).resolve().parent


def build(destination=None):
    out=Path(destination) if destination else ROOT.parent/'ausgabe'
    out.mkdir(parents=True,exist_ok=True)
    files=sorted(p for p in ROOT.rglob('*') if p.is_file()
                 and '__pycache__' not in p.parts and p.suffix!='.pyc'
                 and p.name!='SHA256SUMS')
    lines=[sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(ROOT).as_posix() for p in files]
    (ROOT/'SHA256SUMS').write_text('\n'.join(lines)+'\n')
    files.append(ROOT/'SHA256SUMS')
    target=out/'CST_DUST_Retardierte_Quellenantwort_Pruefpaket.zip'
    with ZipFile(target,'w',compression=ZIP_DEFLATED,compresslevel=9) as archive:
        for path in sorted(files):
            info=ZipInfo(ROOT.name+'/'+path.relative_to(ROOT).as_posix(),date_time=(2026,12,8,12,0,0))
            info.compress_type=ZIP_DEFLATED
            info.external_attr=0o100644<<16
            archive.writestr(info,path.read_bytes(),compress_type=ZIP_DEFLATED,compresslevel=9)
    report=out/'CST_DUST_Retardierte_Quellenantwort.html'
    shutil.copyfile(ROOT/report.name,report)
    summary=out/'CST_DUST_Retardierte_Quellenantwort_Validierung.json'
    shutil.copyfile(ROOT/'Validierung.json',summary)
    with ZipFile(target) as archive:
        assert archive.testzip() is None
        for path in files:
            assert archive.read(ROOT.name+'/'+path.relative_to(ROOT).as_posix())==path.read_bytes()
    receipt={'files':len(files),'manifest_entries':len(lines),'archive_bytes':target.stat().st_size,
             'archive_sha256':sha256(target.read_bytes()).hexdigest(),'report_bytes':report.stat().st_size,
             'report_sha256':sha256(report.read_bytes()).hexdigest()}
    print(json.dumps(receipt,indent=2))
    return receipt


if __name__=='__main__':
    build()
