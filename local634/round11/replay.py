"""Run the four self-contained checks, with Python assertions enabled."""
from pathlib import Path
import subprocess
import sys

if __name__ == '__main__':
    for name in ['class770', 'kernel', 'alpha', 'banks']:
        print('---',name,'---',flush=True)
        subprocess.run([sys.executable,'-B',str(Path(__file__).parent/name/'check.py')],check=True)
