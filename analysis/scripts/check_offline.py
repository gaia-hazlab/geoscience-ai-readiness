"""Run self-contained suites; never invoke acquisition/semantic clients."""
from pathlib import Path
import os
import subprocess
import sys
ROOT = Path(__file__).resolve().parents[1]
META = ROOT / 'integration' / 'metascience_support'
# (label, working directory, start directory, file pattern, PYTHONPATH entries, extra environment).
# The metascience_support suites run from their own folder, as its README prescribes, with
# METASCIENCE_KEYS pointing at a file that does not exist so no local credential file is read.
NO_KEYS = {'METASCIENCE_KEYS': '/nonexistent/metascience-keys.env'}
SUITES = (
    ('tests', ROOT, 'tests', 'test*.py', (ROOT / 'tools',), {}),
    ('tools/ai_readiness/tests', ROOT, 'tools/ai_readiness/tests', 'test*.py', (ROOT / 'tools',), {}),
    ('standalone/tests', ROOT, 'standalone/tests', 'test*.py', (ROOT / 'tools',), {}),
    ('integration/metascience_support/tools (test_*.py)', META, 'tools', 'test_*.py', (), NO_KEYS),
    ('integration/metascience_support/tools/ai_readiness/tests', META, 'tools/ai_readiness/tests',
     'test*.py', (META / 'tools',), NO_KEYS),
)
def main():
    for label, cwd, start, pattern, path, extra in SUITES:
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
