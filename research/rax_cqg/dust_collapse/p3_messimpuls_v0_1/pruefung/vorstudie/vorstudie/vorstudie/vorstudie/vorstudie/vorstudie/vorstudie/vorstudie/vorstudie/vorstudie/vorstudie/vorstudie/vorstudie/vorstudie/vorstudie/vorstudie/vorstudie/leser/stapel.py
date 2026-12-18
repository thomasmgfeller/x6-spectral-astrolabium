# SPDX-License-Identifier: Apache-2.0
from pathlib import Path
from multiprocessing import Pool
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from zeiten import read
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    with Pool(int(sys.argv[1]))as pool:
        for r in pool.imap(read,[json.loads(u,parse_float=str)for u in sys.stdin],chunksize=6):
            print(json.dumps(r,sort_keys=True))
