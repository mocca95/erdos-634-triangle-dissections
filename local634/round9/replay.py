"""Check the ninth-stage papers from source with Python 3 and C++17."""
from pathlib import Path
from subprocess import run
from sys import executable

if not __debug__:
    raise RuntimeError('Assertions required')
root=Path(__file__).resolve().parent
for name in ('extreme/check.py','extreme/theta_check.py','tree/transfer_check.py',
             'tree/check.py','arith/check.py'):
    print(name,flush=True)
    run([executable,'-B',root/name],check=True)
