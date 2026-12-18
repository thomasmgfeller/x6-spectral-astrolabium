# SPDX-License-Identifier: Apache-2.0
"""Neutrale JSON-Zeilen ohne Fallnamen, Referenzwerte oder Ziele."""
import sys,json
from pathlib import Path
from multiprocessing import Pool
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lesen import read

def calc(y):
    interval,states=read(y)
    return [interval.pack() if interval else None,states]
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich.')
    with Pool(int(sys.argv[1])) as workers:
        out=workers.map(calc,[json.loads(line,parse_float=str)for line in sys.stdin],chunksize=12)
    for row in out:print(json.dumps(row,sort_keys=True))
