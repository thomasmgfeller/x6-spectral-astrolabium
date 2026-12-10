#!/usr/bin/env python3
"""Observe one actual full final replay and save evidence outside the tested package."""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time


def snapshot(root):
    result = {}
    for path in sorted(root.rglob('*')):
        assert not path.is_symlink()
        if path.is_file():
            st = path.stat()
            result[path.relative_to(root).as_posix()] = {
                'sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'bytes': st.st_size,
                'mtime_ns': st.st_mtime_ns, 'mode': st.st_mode}
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--package', type=Path, required=True)
    parser.add_argument('--record', type=Path, required=True)
    args = parser.parse_args()
    root, target = args.package.resolve(), args.record.resolve()
    assert root.is_dir() and not target.is_relative_to(root) and not target.exists()
    marker = target.with_name(target.stem + '_Start.json')
    assert not marker.exists(), 'replay already reserved'
    before = snapshot(root)
    command = [sys.executable, '-B', 'alles_pruefen.py']
    environment = os.environ.copy()
    environment.update(PYTHONDONTWRITEBYTECODE='1', PYTHONHASHSEED='0')
    start = datetime.datetime.now(datetime.timezone.utc).isoformat()
    target.parent.mkdir(parents=True, exist_ok=True)
    with marker.open('x') as handle:
        json.dump({'start_utc': start, 'package': str(root), 'command': command,
                   'observer_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}, handle, sort_keys=True)
        handle.write('\n')
    clock = time.perf_counter()
    try:
        process = subprocess.run(command, cwd=root, env=environment, capture_output=True, timeout=3000)
        code, stdout, stderr, timed_out = process.returncode, process.stdout, process.stderr, False
    except subprocess.TimeoutExpired as error:
        code, stdout, stderr, timed_out = None, error.stdout or b'', error.stderr or b'', True
    elapsed = time.perf_counter() - clock
    after = snapshot(root)
    parsed = None
    try:
        parsed = json.loads(stdout)
    except (ValueError, UnicodeDecodeError):
        pass
    passed = (code == 0 and not timed_out and not stderr and before == after
              and isinstance(parsed, dict) and parsed.get('execution_status') == 'PASS'
              and parsed.get('stages_passed') == 12)
    result = {'schema': 'native_weight_difference_observed_final_replay_v0_1', 'execution_status': 'PASS' if passed else 'FAIL',
              'start_utc': start, 'finish_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
              'elapsed_seconds': elapsed, 'package_path': str(root), 'command': command,
              'exit_code': code, 'timed_out': timed_out,
              'stdout': stdout.decode('utf-8', errors='replace'), 'stderr': stderr.decode('utf-8', errors='replace'),
              'stdout_sha256': hashlib.sha256(stdout).hexdigest(), 'stderr_sha256': hashlib.sha256(stderr).hexdigest(),
              'observer_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'start_marker_sha256': hashlib.sha256(marker.read_bytes()).hexdigest(),
              'snapshot_before': before, 'snapshot_after': after,
              'package_membership_bytes_mtimes_modes_unchanged': before == after,
              'environment_overrides': {'PYTHONDONTWRITEBYTECODE': '1', 'PYTHONHASHSEED': '0'},
              'replay_summary': parsed}
    with target.open('x') as handle:
        json.dump(result, handle, ensure_ascii=False, sort_keys=True, indent=2)
        handle.write('\n')
    print(json.dumps({'execution_status': result['execution_status'], 'elapsed_seconds': elapsed,
                      'exit_code': code, 'files': len(before), 'record': str(target)}, sort_keys=True), flush=True)
    raise SystemExit(0 if passed else 1)


if __name__ == '__main__':
    main()
