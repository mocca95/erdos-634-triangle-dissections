"""Reproduce the seventh-stage arithmetic and the depth checks used here."""
from pathlib import Path
from subprocess import run
import sys

if not __debug__:
    raise RuntimeError("Enable assertions.")
root = Path(__file__).resolve().parent
for program in [root/'counts.py', root/'rail.py', root.parent/'round4'/'short_depth.py']:
    print(program.name, flush=True)
    run([sys.executable,'-B',program],check=True)
