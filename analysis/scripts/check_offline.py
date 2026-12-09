"""Run self-contained suites; never invoke acquisition/semantic clients.

By default: tests/, analysis/ai_readiness/tests and analysis/literature_study/tests, the code behind the report and
the Commentary. --with-snapshot adds the two analysis/metascience suites, which test a full-text coder snapshot that
was never run from this repository (pixi task check-snapshot).
"""
from pathlib import Path
import os
import subprocess
import sys
ROOT = Path(__file__).resolve().parents[2]
META = ROOT / 'analysis' / 'metascience'
# (label, working directory, start directory, file pattern, PYTHONPATH entries, extra environment).
# The analysis/metascience suites run from their own folder, as its README prescribes, with
# METASCIENCE_KEYS pointing at a file that does not exist so no local credential file is read.
NO_KEYS = {'METASCIENCE_KEYS': '/nonexistent/metascience-keys.env'}
SUITES = (
    ('tests', ROOT, 'tests', 'test*.py', (ROOT / 'analysis',), {}),
    ('analysis/ai_readiness/tests', ROOT, 'analysis/ai_readiness/tests', 'test*.py', (ROOT / 'analysis',), {}),
    ('analysis/literature_study/tests', ROOT, 'analysis/literature_study/tests', 'test*.py', (ROOT / 'analysis',), {}),
)
SNAPSHOT_SUITES = (
    ('analysis/metascience/tools (test_*.py)', META, 'tools', 'test_*.py', (), NO_KEYS),
    ('analysis/metascience/tools/ai_readiness/tests', META, 'tools/ai_readiness/tests',
     'test*.py', (META / 'tools',), NO_KEYS),
)
def main():
    suites = SUITES + (SNAPSHOT_SUITES if '--with-snapshot' in sys.argv[1:] else ())
    for label, cwd, start, pattern, path, extra in suites:
        env = dict(os.environ)
        env['PYTHONDONTWRITEBYTECODE'] = '1'
        env['PYTHONPATH'] = os.pathsep.join(str(p) for p in path)
        env.update(extra)
        print('Checking ' + label, flush=True)
        result = subprocess.run([sys.executable, '-m', 'unittest', 'discover',
                                 '-s', str(cwd / start), '-p', pattern, '-v'], cwd=cwd, env=env)
        if result.returncode:
            return result.returncode
    return 0
if __name__ == '__main__':
    raise SystemExit(main())
