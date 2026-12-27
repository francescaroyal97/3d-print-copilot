#!/usr/bin/env python3
"""Check a sliced 3mf before it is sent.

    python3 preflight.py file.3mf 2          one color, from slot 2
    python3 preflight.py file.3mf 1,3        two colors, from slots 1 and 3

The numbers are the slots you MEAN each color to come from, in the file's filament order. No AMS? Use 1.
Reads private/printer_now.json from this folder or one above it (or set PRINT_HOME).

Exit code: 0 = OK to send, 1 = do not send yet, 2 = OK once you pick the slot by hand.
"""
import json
import os
import re
import sys
import zipfile

try:
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter
except ImportError:
    sys.exit('numpy or pillow is missing. Run the setup script with --install, then use the .venv Python.')

SAME_COLOR = 20     # color distance: under this, two colors look like the same spool (white and beige are about 28 apart)
PIXELS = 5          # per mm, for the mid-air check
FILAMENT_NAMES = {'GFL99': 'Generic PLA', 'GFA00': 'Bambu PLA Basic', 'GFA01': 'Bambu PLA Matte', 'GFG99': 'Generic PETG'}


# ---------------------------------------------------------------- what's in the printer
def find_printer_file():
    starts = [os.environ.get('PRINT_HOME'), os.getcwd(), os.path.dirname(os.path.abspath(__file__))]
    for start in filter(None, starts):
        folder = os.path.abspath(start)
        while True:
            path = os.path.join(folder, 'private', 'printer_now.json')
            if os.path.exists(path):
                return path
            if os.path.dirname(folder) == folder:
                break
            folder = os.path.dirname(folder)
    sys.exit('No private/printer_now.json found. Use the setup skill first, or run this from your prints folder.')


def load_printer():
    path = find_printer_file()
    try:
        now = json.load(open(path, encoding='utf-8'))
    except ValueError as e:
        sys.exit(f'{path} has a typo in it: {e}')
    if now.get('printer', 'CHANGE ME') == 'CHANGE ME':
        sys.exit('I don\'t know your printer yet. In Claude Code, say "help me set up" first.')
    if not now.get('slots'):
        sys.exit(f'Add at least slot 1 to {path}.')
    for number, slot in now['slots'].items():
        if not re.fullmatch(r'#[0-9A-Fa-f]{6}', slot.get('color', '')) or not slot.get('type'):
            sys.exit(f'Slot {number} in {path} needs a "color" like #FFFFFF and a "type" like Generic PLA.')
    for spot in now.setdefault('keep_clear', []):
        if not (isinstance(spot, dict) and {'what', 'x', 'y', 'below_z'} <= set(spot)):
            sys.exit('Each "keep_clear" spot looks like {"what": "scratch", "x": [10, 20], "y": [10, 20], "below_z": 2}.')
    return now


# ---------------------------------------------------------------- colors and slots
def lab(color):
    """A color as the eye sees it, so distances mean something."""
    c = np.array([int(color.lstrip('#')[i:i+2], 16) for i in (0, 2, 4)], float)/255
    c = np.where(c > .04045, ((c+.055)/1.055)**2.4, c/12.92)
    t = np.array([[.4124, .3576, .1805], [.2126, .7152, .0722], [.0193, .1192, .9505]]) @ c / [.95047, 1, 1.08883]
    t = np.where(t > .008856, np.cbrt(t), 7.787*t+16/116)
    return np.array([116*t[1]-16, 500*(t[0]-t[1]), 200*(t[1]-t[2])])


def distance(a, b):
    return float(np.linalg.norm(lab(a)-lab(b)))


def material(name):
    """PLA, PETG, ... from a filament name."""
    found = re.search(r'PETG|PLA|ABS|ASA|TPU|PVA|PCTG|PET|PC|PA', name.upper())
    return found[0] if found else name.upper()


def studio_picks(filaments, slots):
    """The slot Studio's Send window is likely to choose by itself (seen with Studio 2.9).
    Same filament name wins, and color only decides between slots with the same name."""
    options = []
    for f in filaments:
        for number, slot in slots.items():
            if material(slot['type']) == f['material']:
                options.append((slot['type'] != f['name'], distance(f['color'], slot['color']), f['id'], number))
    picks = {}
    for reuse in (False, True):
        for _, _, fid, number in sorted(options):
            if fid not in picks and (reuse or number not in picks.values()):
                picks[fid] = number
    return picks


# ---------------------------------------------------------------- the file
def open_file(path):
    if not os.path.exists(path):
        sys.exit(f'File not found: {path}')
    if not zipfile.is_zipfile(path):
        sys.exit(f"{path} isn't a 3mf file.")
    z = zipfile.ZipFile(path)
    plates = [n for n in z.namelist() if n.endswith('.gcode')]
    if not plates or 'Metadata/slice_info.config' not in z.namelist():
        sys.exit("This file isn't sliced yet. In Bambu Studio press Slice plate, then File > Export > Export plate sliced file.")
    if len(plates) > 1:
        sys.exit(f'This file has {len(plates)} sliced plates. Export one plate at a time, so each one gets checked.')
    return z, plates[0]


def field(text, pattern, default=''):
    found = re.search(pattern, text)
    return found[1] if found else default


def read_filaments(info):
    out = []
    for tag in re.findall(r'<filament [^>]*>', info):
        code = field(tag, r'tray_info_idx="([^"]*)"')
        kind = field(tag, r'\btype="([^"]*)"')
        out.append({'id': field(tag, r'\bid="(\d+)"'), 'color': field(tag, r'color="(#[0-9A-Fa-f]{6})', '#000000'),
                    'name': FILAMENT_NAMES.get(code, f'{kind or "unknown"} ({code or "no code"})'), 'known': code in FILAMENT_NAMES,
                    'material': material(kind or FILAMENT_NAMES.get(code, ''))})
    return out


def read_moves(gcode, keep_clear):
    """Printed lines by layer height, and how many low moves cross a spot to avoid."""
    x = y = height = layer = 0.
    feature, layers, low = '', {}, 0
    for line in gcode.splitlines():
        if line.startswith('; Z_HEIGHT:'):
            layer = float(line[11:])
        elif line.startswith('; FEATURE:'):
            feature = line[11:]
        elif line[:3] in ('G0 ', 'G1 ', 'G2 ', 'G3 '):
            d = {a: float(b) for a, b in re.findall(r'\b([XYZE])(-?(?:\d+\.?\d*|\.\d+))', line.split(';')[0])}
            nx, ny, nh = d.get('X', x), d.get('Y', y), d.get('Z', height)
            if (nx, ny) != (x, y):
                for spot in keep_clear:
                    if min(height, nh) < spot['below_z']:
                        t = np.linspace(0, 1, 60)
                        px, py = x+(nx-x)*t, y+(ny-y)*t
                        low += bool(((px >= spot['x'][0]) & (px <= spot['x'][1]) & (py >= spot['y'][0]) & (py <= spot['y'][1])).any())
                if d.get('E', 0) > 0 and layer and 'ustom' not in feature:
                    layers.setdefault(layer, []).append((x, y, nx, ny))
            x, y, height = nx, ny, nh
    return layers, low


def starts_in_mid_air(layers):
    """Draw each layer and look for plastic that isn't connected to anything in the three layers below it."""
    every = np.array([line for lines in layers.values() for line in lines])
    x0, y0 = every[:, [0, 2]].min()-3, every[:, [1, 3]].min()-3
    size = (int((every[:, [0, 2]].max()+3-x0)*PIXELS), int((every[:, [1, 3]].max()+3-y0)*PIXELS))

    def draw(lines):
        image = Image.new('L', size)
        pen = ImageDraw.Draw(image)
        for a, b, c, d in lines:
            pen.line([(a-x0)*PIXELS, (b-y0)*PIXELS, (c-x0)*PIXELS, (d-y0)*PIXELS], fill=255, width=2)
        return np.array(image) > 0

    def grow(mask, r):
        return np.array(Image.fromarray((mask*255).astype('uint8')).filter(ImageFilter.MaxFilter(2*r+1))) > 0

    below, found = [], []
    for height in sorted(layers):
        now = draw(layers[height])
        if below:
            held = now & grow(np.any(below, axis=0), 2)
            if (now & ~held).any():
                count = -1
                while held.sum() != count:          # spread along this layer from whatever is held up
                    count = held.sum()
                    held = grow(held, 1) & now
                loose = int((now & ~held).sum())
                if loose > 2:
                    found.append((round(height, 2), round(loose/PIXELS**2, 1)))
        below = (below+[now])[-3:]
    return found


# ---------------------------------------------------------------- the check
def check(path, want):
    now = load_printer()
    z, plate = open_file(path)
    info = z.read('Metadata/slice_info.config').decode()
    settings = json.loads(z.read('Metadata/project_settings.config'))
    stop, by_hand = [], []

    seconds = int(float(field(info, r'prediction" value="([\d.]+)', '0')))
    print(f"{os.path.basename(path)}: {seconds//3600} h {seconds%3600//60} min, {field(info, r'weight. value=.([0-9.]+)', '?')} g")

    # the printer: the whole name has to match, because an A1 mini file is wrong for an A1
    model, mine = (n.replace('Bambu Lab', '').strip().lower() for n in (settings.get('printer_model', ''), now['printer']))
    if model != mine:
        stop.append(f"sliced for {settings.get('printer_model') or 'an unknown printer'}, but your printer is {now['printer']}")

    nozzle, plate_name = (settings.get('nozzle_diameter') or [''])[0], settings.get('curr_bed_type', '')
    if now.get('nozzle') and nozzle and float(nozzle) != float(now['nozzle']):
        stop.append(f"sliced for a {nozzle} mm nozzle, but yours is {now['nozzle']} mm")
    if now.get('plate') and plate_name and plate_name != now['plate']:
        stop.append(f"sliced for the {plate_name}, but yours is the {now['plate']}")

    # colors and slots
    filaments, slots = read_filaments(info), now['slots']
    missing = [s for s in want if s not in slots]
    if missing:
        stop.append(f"slot {', '.join(missing)} isn't in private/printer_now.json (it has {', '.join(slots)})")
    elif len(want) != len(filaments):
        stop.append(f"say which slot each color comes from: the file uses {len(filaments)} ({', '.join(f['color'] for f in filaments)}), you gave {len(want)}")
    else:
        picks = studio_picks(filaments, slots)
        for f, s in zip(filaments, want):
            slot, d = slots[s], distance(f['color'], slots[s]['color'])
            nearest = min(slots, key=lambda k: distance(f['color'], slots[k]['color']))
            same_material = f['material'] == material(slot['type'])
            ok = same_material and d <= SAME_COLOR and distance(f['color'], slots[nearest]['color']) >= d
            print(f"  color {f['id']} {f['color']} {f['name']} -> slot {s} {slot.get('name', '')} {slot['color']}: {'ok' if ok else 'NO MATCH'}")
            if not same_material:
                stop.append(f"color {f['id']} is {f['material']}, but slot {s} holds {material(slot['type'])}. Never print one as the other")
            elif not ok:
                stop.append(f"color {f['id']} ({f['color']}) isn't slot {s}'s color. Load the right spool, or change the file's color to {slot['color']}")
            elif picks.get(f['id']) != s:
                other = picks.get(f['id'])
                by_hand.append(f"color {f['id']}: Studio will probably pick slot {other} ({slots[other].get('name', '')}). Change it to slot {s} in the Send window")
            elif not f['known'] and len(slots) > 1:
                by_hand.append(f"color {f['id']}: I don't know this filament's name, so I can't tell which slot Studio will pick. Check that it says slot {s}")

    # settings
    print(f"  supports {'ON' if settings.get('enable_support') == '1' else 'off'}, brim {settings.get('brim_type')}, {settings.get('wall_loops')} walls, "
          f"{settings.get('layer_height')} mm layers, plate {settings.get('curr_bed_type')}")
    if not (settings.get('different_settings_to_system') or [''])[0]:
        print('  note: no custom settings are marked. If you changed any (supports, walls, infill), run keep_settings.py, or Studio drops them')

    # the printed lines
    layers, low = read_moves(z.read(plate).decode(), now['keep_clear'])
    if not layers:
        stop.append("no printed lines found in this file, so I couldn't check it")
    else:
        if low:
            stop.append(f"{low} low moves cross {', '.join(s['what'] for s in now['keep_clear'])}")
        air = starts_in_mid_air(layers)
        print(f"  {len(layers)} layers, starts in mid-air (height in mm, area in mm2): {air or 'none'}")
        if air:
            stop.append('something starts in mid-air: add support, change the shape, or explain why it is fine')

    if stop:
        print('  => DO NOT SEND YET\n     - '+'\n     - '.join(stop+by_hand))
        return 1
    if by_hand:
        print('  => OK ONCE YOU PICK THE SLOT BY HAND\n     - '+'\n     - '.join(by_hand))
        return 2
    print('  => OK to send')
    return 0


if __name__ == '__main__':
    if len(sys.argv) < 3 or sys.argv[1] in ('-h', '--help'):
        sys.exit(__doc__)
    sys.exit(check(sys.argv[1], [s.strip() for s in sys.argv[2].split(',') if s.strip()]))
