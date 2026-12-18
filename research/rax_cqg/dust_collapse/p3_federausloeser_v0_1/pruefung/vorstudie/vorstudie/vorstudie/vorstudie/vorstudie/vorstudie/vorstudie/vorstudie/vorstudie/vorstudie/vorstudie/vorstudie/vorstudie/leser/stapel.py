# SPDX-License-Identifier: Apache-2.0
import sys,json
from pathlib import Path
from multiprocessing import Pool
sys.path.insert(0,str(Path(__file__).resolve().parent))
import zeiten
def denied(*a):
    raise AssertionError('Materialgleichungen gesperrt')
zeiten.calc=zeiten.bracket=denied
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    with Pool(int(sys.argv[1]))as pool:
        for answer in pool.imap(zeiten.read,[json.loads(v)for v in sys.stdin],chunksize=12):
            print(json.dumps(answer,sort_keys=True))
