"""Reproduce the stage 12 certificates and regression checks, without downloads."""
from pathlib import Path
import subprocess
import sys

BASE = Path(__file__).resolve().parent
SCRIPTS = (
    "stairs/check.py", "stairs/independent.py", "stairs/tile_boundary.py",
    "iso/check.py", "iso/boundary.py", "iso/families.py", "decide770.py",
    "iso/arithmetic.py", "iso/count.py", "iso/family_boundaries.py",
    "spectrum/check.py", "spectrum/independent.py",
    "grid/check.py", "grid/depth.py", "grid/anchors.py",
)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for script in SCRIPTS:
        print("==", script, "==", flush=True)
        subprocess.run([sys.executable, "-B", "-E", str(BASE / script)],
                       cwd=BASE.parents[1], check=True)
    print("All checks completed.")
