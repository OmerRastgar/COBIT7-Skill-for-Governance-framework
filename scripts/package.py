#!/usr/bin/env python3
"""Build a clean delivery zip of an assessment workspace.

Usage:
    python package.py <workspace> <output.zip> [--force]

Excludes scripts, backups and scratch files. Email providers block archives that hold
executable or script files (.ps1, .bat, .js, .exe ...), so those are never included.
Refuses to package if validate.py reports errors, unless --force is given.
"""
import os, subprocess, sys, zipfile

BLOCKED_EXT = {'.ps1', '.bat', '.cmd', '.exe', '.js', '.vbs', '.scr', '.jar', '.msi', '.com', '.sh', '.py', '.pyc'}
SKIP_DIRS = {'__pycache__', '.git', 'node_modules'}
SKIP_PREFIX = ('_backup', 'scratch', 'tmp')
SKIP_NAMES = {'assessment-state.json', '.DS_Store', 'Thumbs.db'}


def main():
    ws, out = sys.argv[1], sys.argv[2]
    force = '--force' in sys.argv
    v = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'validate.py')
    r = subprocess.run([sys.executable, v, ws], capture_output=True, text=True)
    if r.returncode != 0 and not force:
        print(r.stdout[-3000:])
        sys.exit('validation errors: fix them or pass --force')
    n = 0
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
        for root, dirs, files in os.walk(ws):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.lower().startswith(SKIP_PREFIX)]
            for f in files:
                if f in SKIP_NAMES or f.endswith(('.bak', '.tmp', '~')):
                    continue
                if os.path.splitext(f)[1].lower() in BLOCKED_EXT:
                    print('skipped (blocked type):', os.path.join(root, f))
                    continue
                full = os.path.join(root, f)
                if os.path.abspath(full) == os.path.abspath(out):
                    continue
                z.write(full, os.path.relpath(full, ws))
                n += 1
    print(f'wrote {out}: {n} files')


if __name__ == '__main__':
    main()
