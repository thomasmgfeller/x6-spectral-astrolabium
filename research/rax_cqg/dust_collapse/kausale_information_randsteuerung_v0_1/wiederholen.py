"""Replay the three independent registers from the pinned offline archive."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from subprocess import run
import sys

HERE=Path(__file__).resolve().parent


def verify(script):
    result=run([sys.executable,'-B',script],cwd=HERE,capture_output=True,text=True)
    if result.returncode:
        raise RuntimeError(script+'\n'+result.stdout+result.stderr)
    return result.stdout


if __name__=='__main__':
    if not __debug__:raise SystemExit('Ohne -O starten.')
    import argparse
    from pruefen_kausal import manifest
    p=argparse.ArgumentParser()
    p.add_argument('--jobs',type=int,choices=(1,2,3),default=1)
    args=p.parse_args()
    manifest(HERE,'SHA256SUMS')
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        for output in pool.map(verify,('pruefen_kausal.py','registerorte.py','zweigtest.py')):
            print(output,end='')
    print('Alle drei Register aus den archivierten Eingaben reproduziert.')
