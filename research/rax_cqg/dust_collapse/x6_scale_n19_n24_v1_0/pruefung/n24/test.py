# SPDX-License-Identifier: Apache-2.0
from pathlib import Path
from subprocess import check_output
from sys import executable
import sys
if not __debug__:
    raise SystemExit('run without -O')
root=Path(__file__).resolve().parent
def go(*args,data=b''):
    return check_output([executable,'-IBS',*args],input=data,cwd=root)
def read(name):
    return (root/name).read_bytes()
early=go('control.py','early','seed.txt')
assert early==read('inputs.json')
assert go('predict.py',data=early)==read('forecast.json')
assert go('control.py','late','seed.txt')==read('targets.json')
assert go('audit.py')==read('Kontrolle.txt')
sys.stdout.buffer.write(go('score.py','forecast.json','targets.json'))
