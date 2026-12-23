"""Reproduce the exact fourth-stage calculations without editing the saved files."""
import difflib
import os
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
SCRIPTS=('projection','verify','tangent','core','parallel','cuts','rows','ninth','drop','frontier','shifts','mixed','short_depth')


def replay():
    if not __debug__ or os.environ.get('PYTHONOPTIMIZE'):
        raise RuntimeError('Run without PYTHONOPTIMIZE or -O')
    for name in SCRIPTS:
        expected=(ROOT/(name+'.txt')).read_text()
        actual=subprocess.check_output([sys.executable,'-B',name+'.py'],cwd=ROOT,text=True)
        if expected!=actual:
            raise AssertionError(''.join(difflib.unified_diff(
                expected.splitlines(True),actual.splitlines(True),fromfile='saved',tofile='current')))
        print(name,'OK',flush=True)


if __name__=='__main__':
    replay()
