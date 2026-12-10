"""Preflight only: source and schema matching without computing any new witness values."""
import sys,json
from pathlib import Path
sys.path.insert(0,'unabhaengig')
from rechnen import check_cases, check_source
from haupt import polynomial
for f,d in json.loads(Path('eingang/Daten.json').read_bytes())['families'].items():
    check_source(f,d)
    check_cases(f,d)
    assert len(polynomial(d['terms'],len(d['names'])))==48
print('PASS: archived witnesses and input interfaces')
