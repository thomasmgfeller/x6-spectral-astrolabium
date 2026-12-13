"""Offline verification of the X6 Colab receipt and the separate review package."""
import csv
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parent
LOG = 'X6_Lauf_20261213T100351387155Z.json'
BUNDLE = 'X6_Drittpruefung_v1_2.zip'
NOTEBOOK = 'X6_Colab_v1_2.ipynb'
SOURCE = 'b44c1ac7596302503e60d5f0d124b74028d52f35'
ZIP_SHA = 'cc654aa08bd21e09cec0c5bb79dfaa63176b5849ac2ee044ce85f192d6eb25af'
LOG_SHA = 'f0d0ec085c497b6816cdfab01b9d680f1ad1014089942f87c0b173788b0af6ad'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def check(ok, message):
    if not ok:
        raise SystemExit('FAIL · ' + message)


def manifest(content):
    values = {}
    for line in content.splitlines():
        digest, name = line.split('  ', 1)
        path = PurePosixPath(name)
        check(not path.is_absolute() and '..' not in path.parts and name not in values, name)
        values[name] = digest
    return values


def check_bundle():
    prefix = 'X6_Drittpruefung_v1_2/'
    with zipfile.ZipFile(ROOT / BUNDLE) as z:
        files = manifest(z.read(prefix + 'SHA256SUMS').decode())
        paths = [prefix + name for name in [*files, 'SHA256SUMS']]
        check(sorted(z.namelist()) == sorted(paths), 'ZIP inventory')
        for name, expected in files.items():
            check(sha(z.read(prefix + name)) == expected, name)
        model = json.loads(z.read(prefix + 'Eingaben/Modelle.json'))
        boxes = [json.loads(row) for row in z.read(prefix + 'Eingaben/Bereiche.jsonl').splitlines()]
        rows = list(csv.reader(io.StringIO(z.read(prefix + 'Abgabe/Bereiche.csv').decode())))
        check(len(model['faelle']) == 32 and len(boxes) == 256, 'input count')
        keys = [(b['id'], b['fall']) for b in boxes]
        check(len(set(keys)) == len(keys) and len(rows) == 257, 'case keys')
        for box, key, row in zip(boxes, keys, rows[1:], strict=True):
            n = model['faelle'][key[1]]['n']
            check(n in (25, 26) and len(box['zentrum']) == len(box['radius']) == 2*n, 'dimensions')
            check(tuple(row[:2]) == key and len(row) == len(rows[0]) and not any(row[2:]), 'return form')


def main():
    if not __debug__ or sys.argv[1:]:
        raise SystemExit('python3 -B verify.py')
    files = manifest((ROOT / 'SHA256SUMS').read_text(encoding='utf-8'))
    check({LOG, BUNDLE, NOTEBOOK, 'X6_Colab_Pruefbericht_v1_2.html'} <= files.keys(), 'manifest')
    for name, expected in files.items():
        file = ROOT / name
        check(ROOT in file.resolve().parents and not file.is_symlink() and sha(file.read_bytes()) == expected, name)
    log = (ROOT / LOG).read_bytes()
    check(sha(log) == LOG_SHA, 'Colab JSON')
    doc = json.loads(log)
    check(doc['commit'] == SOURCE and doc['sha256_ist'] == doc['sha256_soll'] == ZIP_SHA, 'source')
    check(doc['status'] == 'PASS' and doc['p3'] == 'HOLD' and doc['externe_replikation'] is False, 'status')
    expected = ('\n'.join(doc['protokoll']) + '\n').encode()
    check(sha(expected) == doc['stdout_sha256'], 'recorded stdout')
    notebook = json.loads((ROOT / NOTEBOOK).read_bytes())
    for cell in notebook['cells']:
        if cell['cell_type'] == 'code':
            check(cell['execution_count'] is None and not cell['outputs'], 'unexpected notebook output')
    check_bundle()
    print('OK · Colab-Protokoll, Dateien und 256 leere Rückmeldezeilen', flush=True)
    # The parent first emits a repository-only checksum line, then the original verifier output.
    p = subprocess.run([sys.executable, '-B', 'verify.py'], cwd=ROOT.parent,
                       stdout=subprocess.PIPE, check=True)
    first, sep, actual = p.stdout.partition(b'\n')
    check(first.endswith(ZIP_SHA.encode()) and sep and actual == expected, 'replayed stdout')
    print('PASS · Prüfausgabe entspricht dem gespeicherten Colab-Lauf · P3 HOLD')


if __name__ == '__main__':
    main()
