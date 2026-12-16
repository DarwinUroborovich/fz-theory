#!/usr/bin/env python3
"""Run the finite checks and record their actual outputs and source hashes.

No network calls, downloaded code, random sampling, or external services.
Run without -O: assertions are part of the mathematical checks.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import time


ROOT = Path(__file__).resolve().parent
SCRIPTS = (
    'finite_family_counts.py',
    'memory_controller_checks.py',
    'memory_prior_noise_checks.py',
    'controller_noise_checks.py',
    'intervention_checks.py',
    'recovery_information_checks.py',
    'probability_numerics.py',
)


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--skip-exhaustive', action='store_true',
                        help='Skip the NumPy enumeration of all 8**8 labeled laws.')
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit('Run without -O: assertions must remain enabled.')

    results_dir = ROOT / 'results'
    results_dir.mkdir(parents=True, exist_ok=True)
    logs_dir = results_dir / 'logs'
    logs_dir.mkdir(parents=True, exist_ok=True)
    started = datetime.now(timezone.utc).isoformat()
    env = os.environ.copy()
    env.pop('PYTHONOPTIMIZE', None)
    env['PYTHONIOENCODING'] = 'utf-8'
    env['PYTHONDONTWRITEBYTECODE'] = '1'
    runs = []

    for name in SCRIPTS:
        if args.skip_exhaustive and name == 'finite_family_counts.py':
            runs.append({'script': name, 'status': 'SKIPPED',
                         'reason': 'Explicit --skip-exhaustive option'})
            continue
        # A failed run must not inherit a JSON result from an earlier success.
        (results_dir / (Path(name).stem + '.json')).unlink(missing_ok=True)
        start = time.perf_counter()
        try:
            result = subprocess.run(
                [sys.executable, '-B', str(ROOT / name)], cwd=ROOT, env=env,
                capture_output=True, text=True, encoding='utf-8', timeout=180,
                check=False,
            )
            stdout, stderr, code = result.stdout, result.stderr, result.returncode
            timed_out = False
        except subprocess.TimeoutExpired as exc:
            def decoded(value):
                return value.decode('utf-8', errors='replace') if isinstance(value, bytes) else (value or '')
            stdout, stderr, code = decoded(exc.stdout), decoded(exc.stderr), None
            timed_out = True
        elapsed = time.perf_counter() - start
        stem = Path(name).stem
        stdout_path, stderr_path = logs_dir / (stem + '.stdout.txt'), logs_dir / (stem + '.stderr.txt')
        stdout_path.write_text(stdout, encoding='utf-8')
        stderr_path.write_text(stderr, encoding='utf-8')
        status = 'PASS' if code == 0 and not timed_out else 'FAIL'
        runs.append({
            'script': name, 'status': status, 'exit_code': code,
            'timed_out': timed_out, 'elapsed_seconds': round(elapsed, 6),
            'stdout_file': str(stdout_path.relative_to(ROOT)),
            'stderr_file': str(stderr_path.relative_to(ROOT)),
            'stdout_sha256': sha256(stdout_path),
            'stderr_sha256': sha256(stderr_path),
        })
        print(f'{status}: {name} ({elapsed:.3f} s)', flush=True)

    failed = any(row['status'] == 'FAIL' for row in runs)
    partial = any(row['status'] == 'SKIPPED' for row in runs)
    try:
        numpy_version = importlib.metadata.version('numpy')
    except importlib.metadata.PackageNotFoundError:
        numpy_version = None
    result_files = [results_dir / (Path(row['script']).stem + '.json')
                    for row in runs if row['status'] == 'PASS']
    if any(not p.is_file() for p in result_files):
        failed = True
    report = {
        'status': 'FAIL' if failed else 'PASS_SUBSET' if partial else 'PASS',
        'started_utc': started,
        'finished_utc': datetime.now(timezone.utc).isoformat(),
        'python_version': platform.python_version(),
        'python_implementation': platform.python_implementation(),
        'numpy_version': numpy_version,
        'assertions_enabled': True,
        'source_sha256': {name: sha256(ROOT / name) for name in (*SCRIPTS, 'run_checks.py')},
        'runs': runs,
        'result_sha256': {p.name: sha256(p) for p in result_files if p.is_file()},
        'scope': 'Executed finite enumerations and numerical certificates; general proofs are in the article and mathematical supplement.',
    }
    manifest = results_dir / 'run_manifest.json'
    manifest.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('Overall:', report['status'])
    print('Manifest:', str(manifest.relative_to(ROOT)))
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
