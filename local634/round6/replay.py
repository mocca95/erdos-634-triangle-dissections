"""Run the sixth-stage certificates with one shared enumeration of signed paths."""
from pathlib import Path
import runpy
import sys
import positions

root = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Enable assertions for the proof checks.")
rows=tuple(positions.full())
positions.full=lambda: iter(rows)
positions.main()
for name in ['bank','uniform','extra','reflected']:
    print(name, flush=True)
    runpy.run_path(str(root/(name+'.py')),run_name='__main__')
