"""Reproduce the local calculations from the fifth stage, with assertions on."""
from pathlib import Path
from subprocess import check_output
import sys

here = Path(__file__).resolve().parent
tests = ['check','seam','fan','areas','common','ha','short_pair','two','bottom','corner','cost_check']
for name in tests:
    result = check_output([sys.executable,'-EB',str(here/(name+'.py'))], text=True)
    if name == 'seam':
        assert result == (here/'seam.txt').read_text()
    print(name, result.strip().splitlines()[-1], flush=True)
print(len(tests),'checks completed.')
