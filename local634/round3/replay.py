"""Re-run all deterministic stage 3 experiments without modifying the saved results."""
import subprocess
import sys
from pathlib import Path
import difflib

ROOT=Path(__file__).resolve().parent
def replay():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for name in ("shell", "anchor", "offset", "turned", "single", "pairfans", "audit_general", "check_long"):
        expected=(ROOT/(name+".txt")).read_text()
        result=subprocess.run([sys.executable,"-B",name+".py"],cwd=ROOT,
                              capture_output=True,text=True,check=True)
        if expected!=result.stdout:
            raise AssertionError("".join(difflib.unified_diff(
                expected.splitlines(True),result.stdout.splitlines(True))))
        print(name,"OK")
if __name__=="__main__":
    replay()
