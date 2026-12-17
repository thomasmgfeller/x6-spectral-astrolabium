# SPDX-License-Identifier: Apache-2.0
"""Erste Stufe. Benötigt nur strom.py und ortsweise Eingaben bis zur Gabel."""
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from strom import *
def main():
    q=json.load(sys.stdin)
    assert set(q)=={'folge','programm'}
    R={}
    for i,z,I,source in q['folge']:
        assert i not in R and all(j in R for j in I)
        R[i]=start(*map(Q,q['programm'])) if source else schritt(z,[R[j]for j in I])[0]
    print(json.dumps(R,sort_keys=True,ensure_ascii=False,indent=2,default=str))
if __name__=='__main__':main()
