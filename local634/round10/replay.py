"""Reproduce the new checks and the amended area calculations."""
from pathlib import Path
from subprocess import run
from sys import executable

if not __debug__:
    raise RuntimeError('Assertions required')
root=Path(__file__).resolve().parent
for name in ('../round8/theta/check.py','../round9/extreme/check.py',
             '../round9/extreme/theta_check.py','../round9/tree/check.py',
             '../round9/tree/transfer_check.py','arith/check.py','area/check.py',
             'small/check.py','positions/torus.py','positions/depth.py','positions/gaps.py','positions/one_side.py'):
    print(name,flush=True)
    run([executable,'-B', root/name],check=True)
