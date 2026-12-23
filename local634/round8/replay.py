"""Verify the finite eighth-stage tests. Requires Python 3.10+ and C++17."""
from pathlib import Path
from subprocess import run, check_output
from tempfile import TemporaryDirectory
import os
import sys

if not __debug__:
    raise RuntimeError("Enable assertions.")
root = Path(__file__).resolve().parent
for program in [root/'arith'/'check.py', root/'theta'/'check.py',
                root/'rows.py', root/'paths.py', root.parent/'round4'/'short_depth.py']:
    print(program.relative_to(root.parent), flush=True)
    run([sys.executable,'-B',program],check=True)
with TemporaryDirectory() as work:
    exe = Path(work)/'short'
    flags = ['-std=c++17','-Wall','-O3']
    if sys.platform=='darwin':
        headers = Path(check_output(['xcrun','--show-sdk-path'],text=True).strip())/'usr/include/c++/v1'
        if headers.is_dir():
            flags.extend(['-isystem',str(headers)])
    run([os.environ.get('CXX','c++'), *flags, root/'short.cpp', '-o',exe],check=True)
    out = check_output([exe], text=True)
    print(out,end='')
    assert out.splitlines()==[
        'D=10 profiles 13240 area triples 21302 remaining 0',
        'D=9 profiles 13240 area triples 15878 remaining 0']
