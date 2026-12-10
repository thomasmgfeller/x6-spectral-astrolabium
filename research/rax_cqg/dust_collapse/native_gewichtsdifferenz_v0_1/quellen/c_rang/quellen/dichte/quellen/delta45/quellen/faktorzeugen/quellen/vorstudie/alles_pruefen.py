"""Read-only complete replay, including all unchanged previous studies.

--write-reference assembles expected results only. An observed PASS is emitted
only after all stages complete and package membership, bytes and mtimes agree.
"""
from __future__ import annotations
import argparse
from hashlib import sha256
import importlib.util
import json
import os
from pathlib import Path
import re
import subprocess
import sys

if not __debug__:
    raise RuntimeError('Active assertions are required; Python -O is unsupported.')
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
STEPS = (
    ('197 unveraenderte Quellen und vorab fixierter Vertrag', 'quellen_pruefen.py', [], 60),
    ('Vollstaendige unveraenderte gemischte Randkartenstudie und ihre Quellen', 'quellen/vorstudie/alles_pruefen.py', [], 900),
    ('32 Originalzustaende und alle gehaltenen Eingabeintervalle', 'eingaben_pruefen.py', ['--check'], 60),
    ('Direkte Gq-Ableitung und zwei feste exakte Rangzeugen', 'abhaengigkeit_pruefen.py', ['--check'], 500),
    ('Unabhaengiger Kantenaufbau der Gq-Polynome', 'audit_unabhaengig/symbolisch_pruefen.py', ['--source-study', 'quellen/vorstudie', '--check'], 120),
    ('Unabhaengiger Bareiss-Lauf und direkte Unterdeterminanten', 'audit_unabhaengig/rang_pruefen.py', ['--source-study', 'quellen/vorstudie', '--main-plan', 'Pruefplan.md', '--check'], 500),
    ('32 feste expandierte Zeugenintervalle', 'zeugen_intervalle_pruefen.py', ['--check'], 60),
    ('Unabhaengige Intervallbewertung derselben Zeugen', 'audit_unabhaengig/intervalle_pruefen.py', ['--main-root', '.', '--check'], 120),
    ('Vollstaendiger Vergleich nach getrennten Erstversiegelungen', 'audit_unabhaengig/vergleichen.py', ['--main-root', '.', '--check'], 120),
    ('Vollstaendiger unabhaengiger Intervall-Endpunktvergleich', 'audit_unabhaengig/intervalle_vergleichen.py', ['--main-root', '.', '--check'], 120),
    ('Getrennter Theorieaudit und genaue Anspruchsgrenzen', 'audit_theorie/theorie_pruefen.py', ['--check'], 180),
    ('Integration von Rang, Intervallstatus und Geltungsbereich', 'integration_pruefen.py', ['--check'], 60),
    ('Vollstaendiger deutscher HTML-Bericht und Beleglinks', 'bericht_bauen.py', ['--check'], 60),
)


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()


def safe_name(name):
    assert isinstance(name, str) and name and not any(c in name for c in '\n\r\\')
    p = Path(name)
    assert not p.is_absolute() and '..' not in p.parts and p.as_posix() == name


def files():
    result = {}
    for directory, dirs, names in os.walk(ROOT, followlinks=False):
        folder = Path(directory)
        for name in (*dirs, *names):
            assert not (folder / name).is_symlink(), 'No symlinks in a sealed study'
        for name in names:
            path = folder / name
            rel = path.relative_to(ROOT)
            assert '__pycache__' not in rel.parts and path.suffix not in ('.pyc', '.pyo')
            safe_name(rel.as_posix())
            if rel == Path('SHA256SUMS'):
                continue
            result[rel.as_posix()] = path.read_bytes()
    return dict(sorted(result.items()))


def metadata():
    return {name: (ROOT / name).stat().st_mtime_ns for name in files()}


def manifest_check():
    values = files()
    path = ROOT / 'SHA256SUMS'
    assert path.is_file() and not path.is_symlink()
    manifest = path.read_bytes()
    entries = {}
    for line in manifest.decode().splitlines():
        match = re.fullmatch(r'([0-9a-f]{64})  (.+)', line)
        assert match
        digest, name = match.groups()
        safe_name(name)
        assert name not in entries
        entries[name] = digest
    assert set(entries) == set(values), 'Manifest membership differs'
    for name, raw in values.items():
        assert sha256(raw).hexdigest() == entries[name], name
    return manifest, values


def reference():
    integrated = json.loads((ROOT / 'Integrationsregister.json').read_text())
    assert integrated['execution_status'] == 'PASS'
    environment = json.loads((ROOT / 'Laufumgebung.json').read_text())
    import sympy, mpmath
    assert sympy.__version__ == environment['sympy_version'] == '1.14.0'
    assert mpmath.__version__ == environment['mpmath_version'] == '1.3.0'
    spec = importlib.util.spec_from_file_location('six_argument_html_reference', ROOT / 'bericht_bauen.py')
    renderer = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(renderer)
    raw_html, qa = renderer.build()
    assert (ROOT / renderer.NAME).read_bytes() == raw_html
    assert 'NEXT_CONTRACT_NOT_RUN' in (ROOT / 'Anschlussvertrag.md').read_text()
    hashes = {name: sha256(raw).hexdigest() for name, raw in files().items() if name != 'Validierung.json'}
    return {'schema': 'six_argument_validation_reference_v0_1',
            'record_role': 'DETERMINISTIC_REFERENCE_FOR_READ_ONLY_REPLAY',
            'execution_note': 'Expected verified results; observed replay status is emitted only after all thirteen stages complete.',
            'expected_execution_status': 'PASS', 'source_commit': integrated['source_commit'], 'source_pr': 468,
            'completed_contract': integrated['completed_contract'],
            'scientific_summary': integrated['summary'],
            'source_integrity': {'source_files': 197, 'source_manifest_entries': 196},
            'reproduction_steps': [{'title': title, 'script': script, 'required_execution_status': 'PASS'} for title, script, _, _ in STEPS],
            'html_quality_assurance': qa, 'artifact_sha256': hashes,
            'scientific_interpretation': 'Execution and exact comparison PASS; all 32 stationary fixed-witness rank attempts OPEN.',
            'P3': 'HOLD', 'pilot_radii': '8 NOT_RUN', 'P3_checkpoints': '60 NOT_RUN',
            'physical_boundary_impulse': 'NOT_DERIVED', 'physical_material_transfer': 'NOT_DERIVED',
            'retarded_dynamics': 'NOT_DERIVED', 'common_physical_initial_preparation': 'NOT_PROVED',
            'common_image_overlap': 'NOT_PROVED', 'next_contract': 'NEXT_CONTRACT_NOT_RUN',
            'next_contract_sha256': sha256((ROOT / 'Anschlussvertrag.md').read_bytes()).hexdigest(),
            'independence_limit': 'Separate internal implementations using common immutable raw sources; no external replication or proof assistant.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-reference', action='store_true')
    args = parser.parse_args()
    if args.write_reference:
        assert not (ROOT / 'SHA256SUMS').exists()
        raw = encoded(reference())
        (ROOT / 'Validierung.json').write_bytes(raw)
        print(json.dumps({'assembly': 'REFERENCE_WRITTEN', 'full_replay': 'NOT_RUN_BY_THIS_COMMAND',
                          'reference_sha256': sha256(raw).hexdigest()}, sort_keys=True))
        return
    before_manifest, before = manifest_check()
    before_meta = metadata()
    manifest_mtime = (ROOT / 'SHA256SUMS').stat().st_mtime_ns
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONHASHSEED='0')
    for title, script, extra, timeout in STEPS:
        print('Pruefe: ' + title, flush=True)
        result = subprocess.run([sys.executable, '-B', str(ROOT / script), *extra],
                                cwd=ROOT, env=env, capture_output=True, text=True, timeout=timeout)
        if result.returncode:
            print(result.stdout, end='')
            print(result.stderr, end='', file=sys.stderr)
            raise AssertionError('Replay failed: ' + script)
        print('PASS: ' + title, flush=True)
    expected = encoded(reference())
    assert (ROOT / 'Validierung.json').read_bytes() == expected
    after_manifest, after = manifest_check()
    after_meta = metadata()
    assert before_manifest == after_manifest and before == after, 'Replay changed bytes or membership'
    assert before_meta == after_meta and manifest_mtime == (ROOT / 'SHA256SUMS').stat().st_mtime_ns, 'Replay changed mtimes'
    print(json.dumps({'schema': 'six_argument_observed_replay_v0_1', 'execution_status': 'PASS',
                      'replay_mode': 'READ_ONLY_ALL_THIRTEEN_STAGES', 'stages': len(STEPS),
                      'package_files': len(after) + 1, 'source_files': 197,
                      'symbolic_systems': 2, 'C_polynomial_cells': 396,
                      'generic_rank_by_order': {'N25': 6, 'N26': 6},
                      'stationary_fixed_witness_status_counts': {'OPEN': 32},
                      'scientific_witness_evaluations': 32, 'alternative_witnesses': 0,
                      'bytes_membership_and_mtimes': 'UNCHANGED',
                      'validation_reference_sha256': sha256(expected).hexdigest(),
                      'manifest_sha256': sha256(after_manifest).hexdigest(),
                      'P3': 'HOLD', 'pilot_radii': '8 NOT_RUN', 'P3_checkpoints': '60 NOT_RUN'}, sort_keys=True))


if __name__ == '__main__':
    main()
