"""Validate every level included in the packed build, including new levels."""
import ast
from pathlib import Path
import subprocess
import sys

module = ast.parse(Path('play/build.py').read_text())
levels = next(ast.literal_eval(n.value) for n in module.body if isinstance(n, ast.Assign)
              and any(isinstance(t, ast.Name) and t.id == 'LEVELS' for t in n.targets))
subprocess.run(['node', 'check/paws.js'], check=True)
for folder, *_ in levels:
    print(f'Checking {folder}', flush=True)
    if folder == 'testroom':
        subprocess.run(['node', 'check/test-room.js'], check=True)
    else:
        subprocess.run(['node', 'check/check.js', folder], check=True)
        subprocess.run([sys.executable, 'check/browser.py', folder], check=True)
