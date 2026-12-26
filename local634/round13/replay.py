"""Run the stage 13 certificates and regression tests without downloads."""
from pathlib import Path
import subprocess
import sys

BASE = Path(__file__).resolve().parent
SCRIPTS = (
    "closure/independent.py --all", "closure/check.py", "closure/geometry.py",
    "closure/large.py", "closure/negative.py", "progressions/check.py", "progressions/recheck.py",
    "formula/bound.py", "formula/angles.py", "formula/packing.py", "formula/examples.py",
    "formula/small.py 4", "formula/checkmaps.py 4", "formula/checkroots.py",
)

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for command in SCRIPTS:
        script, *args = command.split()
        print("==", command, "==", flush=True)
        subprocess.run([sys.executable, "-B", "-E", str(BASE / script), *args],
                       cwd=BASE.parents[1], check=True)
    print("All checks completed.")
