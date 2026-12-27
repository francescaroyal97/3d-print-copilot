#!/usr/bin/env python3
"""Make a folder ready for the print harness. It never overwrites a file that's already there.

python3 setup.py [folder] [--install]      --install also puts numpy and pillow in <folder>/.venv
"""
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def copy_missing(source, target):
    for folder, _, files in os.walk(source):
        to = os.path.join(target, os.path.relpath(folder, source))
        os.makedirs(to, exist_ok=True)
        for name in files:
            if name == '.DS_Store':
                continue
            new = os.path.normpath(os.path.join(to, name))
            if os.path.exists(new):
                print('  kept   ', os.path.relpath(new, target))
            else:
                shutil.copy(os.path.join(folder, name), new)
                print('  made   ', os.path.relpath(new, target))


def ignore_private(home):
    """Keep private/ and prints/ out of git, if this folder ever becomes a git project."""
    path = os.path.join(home, '.gitignore')
    text = open(path, encoding='utf-8').read() if os.path.exists(path) else ''
    lines = text.splitlines()
    missing = [k for k in ('private/', 'prints/', '.venv/') if k not in lines and k + '*' not in lines]
    if missing:
        with open(path, 'a', encoding='utf-8') as f:
            f.write(('\n' if text and not text.endswith('\n') else '') + '\n'.join(missing) + '\n')


def find_app(command, places):
    return shutil.which(command) or next((p for p in places if os.path.exists(p)), None)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    home = os.path.abspath(args[0] if args else '.')
    os.makedirs(os.path.join(home, 'prints'), exist_ok=True)
    print('Setting up', home)
    copy_missing(os.path.join(HERE, 'template'), home)
    ignore_private(home)

    python = os.path.join(home, '.venv', *(['Scripts', 'python.exe'] if os.name == 'nt' else ['bin', 'python']))
    if '--install' in sys.argv:
        if not os.path.exists(python):
            subprocess.check_call([sys.executable, '-m', 'venv', os.path.join(home, '.venv')])
        subprocess.check_call([python, '-m', 'pip', 'install', '--quiet', 'numpy', 'pillow'])
    if not os.path.exists(python):
        python = sys.executable
    ready = subprocess.call([python, '-c', 'import numpy, PIL'], stderr=subprocess.DEVNULL) == 0

    windows = os.environ.get('ProgramFiles', r'C:\Program Files')
    print('\nCheck:')
    print('  file checks  ', 'ready, run them with ' + python if ready else 'numpy or pillow is missing: run this again with --install')
    for label, app in (
        ('Bambu Studio', find_app('bambu-studio', ['/Applications/BambuStudio.app', windows + r'\Bambu Studio\bambu-studio.exe'])),
        ('OpenSCAD', find_app('openscad', ['/Applications/OpenSCAD.app', windows + r'\OpenSCAD\openscad.exe'])),
        ('Blender', find_app('blender', ['/Applications/Blender.app'])),
    ):
        print(f'  {label:13}', app or 'not found' + (' (optional)' if label == 'Blender' else ''))
    print('\nNext: fill in private/about-me.md and private/printer_now.json.')


if __name__ == '__main__':
    main()
