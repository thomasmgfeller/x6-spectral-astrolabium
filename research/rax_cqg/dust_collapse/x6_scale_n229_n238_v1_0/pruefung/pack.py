# SPDX-License-Identifier: Apache-2.0
from pathlib import Path
from zipfile import ZipFile, ZipInfo
base=Path(__file__).resolve().parent
with ZipFile('X6_SCALE_N229_N238_Pruefpaket.zip','w') as out:
    for path in sorted(base.rglob('*'),key=lambda f:f.relative_to(base).as_posix()):
        if not path.is_file() or '__pycache__' in path.parts:
            continue
        info=ZipInfo('X6_SCALE_N229_N238/'+path.relative_to(base).as_posix(),(2026,12,28,12,0,0))
        info.create_system=3
        info.external_attr=0o100644<<16
        out.writestr(info,path.read_bytes())
