#!/usr/bin/env python3
"""Make a folder ready for 3D Print Copilot. It never overwrites a file that's already there.

python3 setup.py [folder]                  make the folder and look for the apps
python3 setup.py [folder] --install        also put numpy and pillow in <folder>/.venv
python3 setup.py [folder] --printer "A1 mini" [--nozzle 0.4] [--plate "Textured PEI Plate"]
                                           check the printer's name and save it with its build size
"""
import argparse
import json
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


def profiles_folder():
    windows = os.environ.get('ProgramFiles', r'C:\Program Files')
    for place in (os.environ.get('BAMBU_PROFILES', ''), '/Applications/BambuStudio.app/Contents/Resources/profiles/BBL',
                  os.path.join(windows, 'Bambu Studio', 'resources', 'profiles', 'BBL')):
        if place and os.path.isdir(os.path.join(place, 'machine')):
            return os.path.join(place, 'machine')
    return None


def machine(folder, name):
    """One of Bambu Studio's own printer profiles, with everything it builds on filled in."""
    own = json.load(open(os.path.join(folder, name+'.json'), encoding='utf-8'))
    out = machine(folder, own['inherits']) if own.get('inherits') else {}
    out.update(own)
    return out


def save_printer(home, printer, nozzle, plate):
    path = os.path.join(home, 'private', 'printer_now.json')
    now = json.load(open(path, encoding='utf-8'))
    name, folder = printer.replace('Bambu Lab', '').strip(), profiles_folder()
    if folder:
        end = f' {nozzle} nozzle.json'
        known = {f[len('Bambu Lab '):-len(end)]: f[:-5] for f in os.listdir(folder) if f.startswith('Bambu Lab ') and f.endswith(end)}
        match = next((k for k in known if k.lower() == name.lower()), None)
        if not match:
            sys.exit(f'"{printer}" with a {nozzle} mm nozzle isn\'t in Bambu Studio. It knows: ' + ', '.join(sorted(known)))
        name, profile = match, machine(folder, known[match])
        corners = [[float(n) for n in c.split('x')] for c in profile['printable_area']]
        now['build_size_mm'] = [round(max(c[i] for c in corners)-min(c[i] for c in corners)) for i in (0, 1)] + [round(float(profile['printable_height']))]
    else:
        print("Bambu Studio isn't installed here, so I couldn't check the name or the build size.")
    now['printer'], now['nozzle'] = name, nozzle
    if plate:
        now['plate'] = plate
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(now, f, indent=2)
    print('Saved:', name, '| nozzle', nozzle, 'mm | plate', now.get('plate', 'unknown'), '| build size', now.get('build_size_mm', 'unknown'))


def main():
    ask = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ask.add_argument('folder', nargs='?', default='.')
    ask.add_argument('--install', action='store_true')
    ask.add_argument('--printer')
    ask.add_argument('--nozzle', default='0.4')
    ask.add_argument('--plate')
    args = ask.parse_args()
    home = os.path.abspath(args.folder)
    os.makedirs(os.path.join(home, 'prints'), exist_ok=True)
    print('Setting up', home)
    copy_missing(os.path.join(HERE, 'template'), home)
    ignore_private(home)
    if args.printer:
        return save_printer(home, args.printer, args.nozzle, args.plate)

    python = os.path.join(home, '.venv', *(['Scripts', 'python.exe'] if os.name == 'nt' else ['bin', 'python']))
    if args.install:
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
    print('\nNext: the intake questions. In Claude Code, say "help me set up".')


if __name__ == '__main__':
    main()
