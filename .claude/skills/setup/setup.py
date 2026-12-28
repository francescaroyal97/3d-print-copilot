#!/usr/bin/env python3
"""Make a folder ready for 3D Print Copilot. It never overwrites a file that's already there.

python3 setup.py [folder]                  make the folder, look for the apps and say how to get the missing ones
python3 setup.py [folder] --design-with openscad,blender
                                           save the design tools they chose, so only those apps are asked for
python3 setup.py [folder] --test           also make a tiny cube with OpenSCAD and Blender, to prove they work
python3 setup.py [folder] --install        also put numpy and pillow in <folder>/.venv
python3 setup.py [folder] --printer "A1 mini" [--nozzle 0.4] [--plate "Textured PEI Plate"]
                                           check the printer's name and save it with its build size
"""
import argparse
import glob
import json
import os
import shutil
import subprocess
import sys
import tempfile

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


PROGRAMS = os.environ.get('ProgramFiles', r'C:\Program Files')
# name, what it's for, command, usual places, Homebrew (Mac), winget (Windows), download page
APPS = (
    ('Bambu Studio', 'gets designs ready and sends them to the printer', 'bambu-studio',
     ['/Applications/BambuStudio.app/Contents/MacOS/BambuStudio', PROGRAMS + r'\Bambu Studio\bambu-studio.exe'],
     'brew install --cask bambu-studio', 'winget install --id Bambulab.Bambustudio -e', 'https://bambulab.com/en/download/studio'),
    ('OpenSCAD', 'boxes, stands, clips and anything that has to fit', 'openscad',
     ['/Applications/OpenSCAD.app/Contents/MacOS/OpenSCAD', PROGRAMS + r'\OpenSCAD\openscad.com', PROGRAMS + r'\OpenSCAD\openscad.exe'],
     'brew install --cask openscad@snapshot', 'winget install --id OpenSCAD.OpenSCAD -e', 'https://openscad.org/downloads.html'),
    ('Blender', 'animals, faces and soft shapes', 'blender',
     ['/Applications/Blender.app/Contents/MacOS/Blender'] + sorted(glob.glob(PROGRAMS + r'\Blender Foundation\Blender *\blender.exe'), reverse=True),
     'brew install --cask blender', 'winget install --id BlenderFoundation.Blender -e', 'https://www.blender.org/download/'),
)


# the design tools to choose from: what to call it, and the app it needs on this computer
DESIGN = {'makerworld': ('MakerWorld', None), '3d-builds': ('Claude 3D Builds', None),
          'openscad': ('OpenSCAD', 'OpenSCAD'), 'blender': ('Blender', 'Blender')}


def load(home, name):
    path = os.path.join(home, 'private', name)
    if not os.path.exists(path):
        return {}
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def save_tools(home, text):
    chosen = list(dict.fromkeys(t.strip().lower() for t in text.split(',') if t.strip()))
    wrong = [t for t in chosen if t not in DESIGN]
    if wrong or not chosen:
        sys.exit(f"I don't know the design tool {', '.join(wrong) or '(none given)'}. Choose from: {', '.join(DESIGN)}")
    apps = load(home, 'software.json')
    apps['design_with'] = chosen
    with open(os.path.join(home, 'private', 'software.json'), 'w', encoding='utf-8') as f:
        json.dump(apps, f, indent=2)
    print('Saved: designing with', ', '.join(DESIGN[t][0] for t in chosen))


def find_app(command, places):
    return next((p for p in places if os.path.exists(p)), None) or shutil.which(command)


def makes_a_cube(name, app):
    """Ask the app for a small cube and see if a file comes out."""
    with tempfile.TemporaryDirectory() as folder:
        stl = os.path.join(folder, 'cube.stl')
        if name == 'OpenSCAD':
            scad = os.path.join(folder, 'cube.scad')
            with open(scad, 'w') as f:
                f.write('cube(20);')
            command = [app, '-o', stl, scad]
        else:
            command = [app, '--background', '--factory-startup', '--python-expr', f'import bpy; bpy.ops.wm.stl_export(filepath={stl!r})']
        try:
            subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
        except (OSError, subprocess.TimeoutExpired):
            return False
        return os.path.exists(stl) and os.path.getsize(stl) > 0


def check_apps(home, test):
    """Say which apps are here and how to get the rest, and save where they are for later.
    Returns the apps they need that aren't ready."""
    chosen = load(home, 'software.json').get('design_with', [])
    found, not_ready = ({'design_with': chosen} if chosen else {}), []
    installer = 'brew' if sys.platform == 'darwin' else 'winget' if os.name == 'nt' else None
    for name, purpose, command, places, brew, winget, page in APPS:
        app = find_app(command, places)
        needed = name == 'Bambu Studio' or name in [DESIGN[t][1] for t in chosen]
        if not app and chosen and not needed:
            print(f"  {name:13} not here, and you don't need it for what you chose")
            continue
        if not app:
            if needed:
                not_ready.append(name)
            print(f'  {name:13} MISSING: {purpose}')
            if installer and shutil.which(installer):
                print(f'{"":16}get it:  {brew if installer == "brew" else winget}')
            print(f'{"":16}or from: {page}')
            continue
        found[name] = app
        works = ''
        if test and name != 'Bambu Studio' and (needed or not chosen):
            if makes_a_cube(name, app):
                works = ' (tested, works)'
            else:
                works = ' (found, but the test cube failed: open the app once, then test again)'
                not_ready.append(name)
        print(f'  {name:13} {app}{works}')
    with open(os.path.join(home, 'private', 'software.json'), 'w', encoding='utf-8') as f:
        json.dump(found, f, indent=2)
    return not_ready


def checklist(home, checks_ready, not_ready):
    """What's done and what's left, in the order to do it."""
    chosen = load(home, 'software.json').get('design_with', [])
    printer = load(home, 'printer_now.json').get('printer', 'CHANGE ME')
    with open(os.path.join(home, 'private', 'about-me.md'), encoding='utf-8') as f:
        first = next((line.split(':', 1)[1].strip() for line in f if line.startswith('- What I want to make first:')), '')
    steps = [
        ('Say what to make first', bool(first)),
        ('Choose how to design' + (': ' + ', '.join(DESIGN[t][0] for t in chosen) if chosen else ''), bool(chosen)),
        ('Get the apps' + (', still missing or not working: ' + ', '.join(not_ready) if not_ready else ''), bool(chosen) and not not_ready),
        ('Turn on the file checks', checks_ready),
        ('Say which printer it is' + (': ' + printer if printer != 'CHANGE ME' else ''), printer != 'CHANGE ME'),
    ]
    print('\nYour setup:')
    for text, done in steps:
        print(f"  [{'x' if done else ' '}] {text}")
    print("  I can't see these, so check them yourself: the printer shows under Device in Bambu Studio,")
    print('  and private/printer_now.json lists the spools that are really loaded.')
    left = next((text for text, done in steps if not done), None)
    print('\nNext: ' + (left + '. In Claude Code, say "help me set up".' if left else 'your first print. In Claude Code, say what you want to make.'))


def profiles_folder():
    for place in (os.environ.get('BAMBU_PROFILES', ''), '/Applications/BambuStudio.app/Contents/Resources/profiles/BBL',
                  os.path.join(PROGRAMS, 'Bambu Studio', 'resources', 'profiles', 'BBL')):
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
    ask.add_argument('--test', action='store_true')
    ask.add_argument('--design-with')
    ask.add_argument('--printer')
    ask.add_argument('--nozzle', default='0.4')
    ask.add_argument('--plate')
    args = ask.parse_args()
    home = os.path.abspath(args.folder)
    os.makedirs(os.path.join(home, 'prints'), exist_ok=True)
    print('Setting up', home)
    copy_missing(os.path.join(HERE, 'template'), home)
    ignore_private(home)
    if args.design_with is not None:
        save_tools(home, args.design_with)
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

    print('\nCheck:')
    print('  file checks  ', 'ready, run them with ' + python if ready else 'numpy or pillow is missing: run this again with --install')
    checklist(home, ready, check_apps(home, args.test))


if __name__ == '__main__':
    main()
