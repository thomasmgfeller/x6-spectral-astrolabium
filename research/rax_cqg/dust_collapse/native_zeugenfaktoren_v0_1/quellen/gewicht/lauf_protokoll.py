#!/usr/bin/env python3
"""Observe one actual first process; exclusive start marker prevents silent retries."""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parent


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def snapshot(paths):
    result = {}
    for path in sorted(paths):
        source = ROOT / path
        st = source.stat()
        result[path] = {'sha256': digest(source), 'bytes': st.st_size,
                        'mtime_ns': st.st_mtime_ns, 'mode': st.st_mode}
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--record', required=True, type=Path)
    parser.add_argument('--timeout', type=int, default=540)
    parser.add_argument('command', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    command = args.command[1:] if args.command and args.command[0] == '--' else args.command
    assert command and not (ROOT / 'SHA256SUMS').exists()
    record = (ROOT / args.record).resolve()
    assert record.is_relative_to(ROOT) and not record.exists()
    marker = record.with_name(record.stem + '_Start.json')
    assert not marker.exists(), 'first attempt already reserved; no silent retry'
    source_set = {p.relative_to(ROOT).as_posix() for p in (ROOT / 'quellen').rglob('*') if p.is_file()}
    code_set = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*.py') if p.is_file()}
    sealed = ROOT / 'Planversiegelung.json'
    plan = json.loads(sealed.read_text()) if sealed.exists() else None
    if 'symbolic' in command or 'intervals' in command:
        assert plan is not None, 'science requires the pre-execution seal'
    paths = set(plan['files']) | {'Planversiegelung.json'} if plan else source_set
    if plan:
        assert source_set == {p for p in plan['files'] if p.startswith('quellen/')}
        assert code_set == {p for p in plan['files'] if p.endswith('.py')}
        for path, expected in plan['files'].items():
            assert digest(ROOT / path) == expected
    before = snapshot(paths)
    environment = os.environ.copy()
    environment.update(PYTHONDONTWRITEBYTECODE='1', PYTHONHASHSEED='0')
    actual_command = [sys.executable, '-B', *command]
    start = {'schema': 'native_weight_difference_exclusive_first_process_start_v0_1',
             'start_utc': now(), 'command': actual_command,
             'timeout_seconds': args.timeout, 'plan_sha256': digest(sealed) if plan else None,
             'observer_sha256': digest(__file__),
             'record': str(record.relative_to(ROOT))}
    record.parent.mkdir(parents=True, exist_ok=True)
    with marker.open('xb') as handle:
        handle.write(encoded(start))
    clock = time.perf_counter()
    try:
        process = subprocess.run(actual_command, cwd=ROOT, env=environment,
                                 capture_output=True, timeout=args.timeout)
        code, stdout, stderr, timed_out = process.returncode, process.stdout, process.stderr, False
    except subprocess.TimeoutExpired as error:
        code, stdout, stderr, timed_out = None, error.stdout or b'', error.stderr or b'', True
    elapsed = time.perf_counter() - clock
    after = snapshot(paths)
    source_after = {p.relative_to(ROOT).as_posix() for p in (ROOT / 'quellen').rglob('*') if p.is_file()}
    code_after = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*.py') if p.is_file()}
    immutable = before == after and source_set == source_after and code_set == code_after
    observed = None
    try:
        observed = json.loads(stdout)
    except (ValueError, UnicodeDecodeError):
        pass
    status = 'PASS' if code == 0 and not timed_out and not stderr and immutable else 'FAIL'
    if code == 2 and immutable and not timed_out:
        status = 'NOT_CERTIFIED'
    result = {'schema': 'native_weight_difference_observed_first_process_v0_1', 'execution_status': status,
              'start_marker_sha256': digest(marker), 'start_utc': start['start_utc'], 'finish_utc': now(),
              'elapsed_seconds': elapsed, 'command': actual_command, 'timeout_seconds': args.timeout,
              'exit_code': code, 'timed_out': timed_out,
              'stdout': stdout.decode('utf-8', errors='replace'),
              'stderr': stderr.decode('utf-8', errors='replace'),
              'stdout_sha256': hashlib.sha256(stdout).hexdigest(),
              'stderr_sha256': hashlib.sha256(stderr).hexdigest(),
              'plan_sha256': start['plan_sha256'], 'observer_sha256': digest(__file__),
              'snapshot_before': before, 'snapshot_after': after,
              'sealed_source_code_membership_bytes_mtimes_modes_unchanged': immutable,
              'source_membership_before': sorted(source_set), 'source_membership_after': sorted(source_after),
              'python_code_membership_before': sorted(code_set), 'python_code_membership_after': sorted(code_after),
              'parsed_process_summary': observed,
              'environment_overrides': {'PYTHONDONTWRITEBYTECODE': '1', 'PYTHONHASHSEED': '0'}}
    with record.open('xb') as handle:
        handle.write(encoded(result))
    print(json.dumps({'execution_status': status, 'record': str(record.relative_to(ROOT)),
                      'elapsed_seconds': elapsed, 'exit_code': code,
                      'sealed_files_unchanged': immutable}, sort_keys=True), flush=True)
    raise SystemExit(0 if status == 'PASS' else 2)


if __name__ == '__main__':
    main()
