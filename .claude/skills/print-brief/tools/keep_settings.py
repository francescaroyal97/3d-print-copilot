#!/usr/bin/env python3
"""Make Bambu Studio keep the custom settings of a 3mf that was sliced from the command line.

    python3 keep_settings.py file.3mf ...

Without this, Studio quietly goes back to the stock profile (supports off, default walls) when it opens the file.
Files you slice in Studio itself don't need it.
"""
import json
import os
import sys
import zipfile


def profiles_folder():
    """Where Bambu Studio keeps its stock profiles. Set BAMBU_PROFILES if yours is somewhere else."""
    places = [os.environ.get('BAMBU_PROFILES', ''),
              '/Applications/BambuStudio.app/Contents/Resources/profiles/BBL',
              os.path.join(os.environ.get('ProgramFiles', r'C:\Program Files'), 'Bambu Studio', 'resources', 'profiles', 'BBL')]
    for place in places:
        if place and os.path.isdir(place):
            return place
    sys.exit("Can't find Bambu Studio's profiles. Set BAMBU_PROFILES to its resources/profiles/BBL folder.")


def profile(kind, name):
    """A stock profile with everything it builds on filled in."""
    path = os.path.join(profiles_folder(), kind, name+'.json')
    if not os.path.exists(path):
        raise FileNotFoundError(f'"{name}" isn\'t one of Bambu\'s stock profiles. If you saved it under your own name, open the file in Studio and check the settings by eye.')
    own = json.load(open(path, encoding='utf-8'))
    out = profile(kind, own['inherits']) if own.get('inherits') else {}
    for part in own.get('include', []):
        out.update(profile(kind, part))
    out.update({k: v for k, v in own.items() if k not in ('inherits', 'include')})
    return out


NOT_SETTINGS = {'name', 'type', 'from', 'setting_id', 'instantiation', 'description', 'compatible_printers', 'print_settings_id'}
ALWAYS_MARK = ('brim_type', 'support_interface_top_layers', 'support_interface_spacing', 'tree_support_auto_brim', 'tree_support_brim_width',
               'brim_object_gap', 'seam_position', 'support_style', 'support_on_build_plate_only')


def fix(path):
    name, temp = 'Metadata/project_settings.config', path+'.tmp'
    as_list = lambda v: v if isinstance(v, list) else [v]
    with zipfile.ZipFile(path) as z:
        settings = json.loads(z.read(name))
        stock = profile('process', settings['print_settings_id'])
        changed = {k for k in stock if k in settings and k not in NOT_SETTINGS and as_list(settings[k]) != as_list(stock[k])}
        changed |= {k for k in ALWAYS_MARK if k in settings and k not in stock}
        settings['different_settings_to_system'][0] = ';'.join(sorted(changed))
        with zipfile.ZipFile(temp, 'w', zipfile.ZIP_DEFLATED) as out:
            for item in z.infolist():
                out.writestr(item, json.dumps(settings, indent=4) if item.filename == name else z.read(item.filename), zipfile.ZIP_DEFLATED)
    os.replace(temp, path)
    return settings['different_settings_to_system'][0]


if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] in ('-h', '--help'):
        sys.exit(__doc__)
    for path in sys.argv[1:]:
        if not os.path.exists(path) or not zipfile.is_zipfile(path):
            sys.exit(f"{path} isn't a 3mf file.")
        try:
            print(os.path.basename(path), '-> kept:', fix(path) or 'nothing was changed from the stock profile')
        except (FileNotFoundError, KeyError) as e:
            sys.exit(f'{os.path.basename(path)}: {e}')
