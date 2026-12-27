#!/usr/bin/env python3
"""Final look at the SHAPE before a print is sent (preflight.py checks the sliced file; run both).
python3 final_check.py model_as_printed.stl [--good last_good_print.stl] [--pics folder]
Reports size, how much touches the plate, and where the underside is too flat to print cleanly, next to a print that came out well.
--pics saves plain gray close-ups from every side: LOOK AT ALL OF THEM. No tool here can tell that toes look wrong.
Checks inspired by himanshusaleria/3d-printing-skills and KvashaIhor/print-studio (MIT); own code."""
import sys, os, shutil, argparse, subprocess, tempfile, numpy as np
def load(p):
    b = open(p, 'rb').read(); n = int(np.frombuffer(b[80:84], '<u4')[0])
    if len(b) != 84+50*n: sys.exit(p+' is not a binary STL')
    return np.frombuffer(b[84:], np.dtype([('n', '<3f4'), ('v', '<9f4'), ('a', '<u2')]))['v'].reshape(-1, 3, 3).astype(float)
def spots(c, a, cell=1.0):                      # group nearby faces into named places
    k = np.floor(c/cell).astype(int); cells = {}
    for i, t in enumerate(map(tuple, k)): cells.setdefault(t, []).append(i)
    out = []
    while cells:
        q = [next(iter(cells))]; got = cells.pop(q[0])
        while q:
            x, y, z = q.pop()
            for d in np.ndindex(3, 3, 3):
                m = (x+d[0]-1, y+d[1]-1, z+d[2]-1)
                if m in cells: got += cells.pop(m); q.append(m)
        out.append((a[got].sum(), np.average(c[got], 0, a[got]), c[got][:, 2].min(), c[got][:, 2].max()))
    return sorted(out, key=lambda s: -s[0])
def look(p):
    T = load(p); lo, hi = T.min((0, 1)), T.max((0, 1)); T -= [(lo[0]+hi[0])/2, (lo[1]+hi[1])/2, lo[2]]
    n = np.cross(T[:, 1]-T[:, 0], T[:, 2]-T[:, 0]); l = np.linalg.norm(n, axis=1); a = l/2; ok = l > 1e-12; T, n, a = T[ok], n[ok]/l[ok, None], a[ok]; c = T.mean(1)
    flat = (n[:, 2] < -0.98) & (c[:, 2] < 0.05); off = c[:, 2] > 0.3; lean = np.degrees(np.arcsin(np.clip(-n[:, 2], -1, 1)))     # 0 = straight wall, 90 = flat ceiling
    r = dict(size=hi-lo, plate=a[flat].sum())
    for d in (45, 60, 75): r[d] = a[off & (lean > d)].sum()
    m = off & (lean > 60); r['spots'] = [s for s in spots(c[m], a[m]) if s[0] > 1.0][:8]; return r
def show(name, r):
    print(f"{name}\n  size {r['size'].round(1)} mm, touches the plate {r['plate']:.0f} mm2\n  undersides leaning more than 45/60/75 degrees: {r[45]:.0f} / {r[60]:.0f} / {r[75]:.0f} mm2")
    for s, m, z0, z1 in r['spots']: print(f"    {s:5.1f} mm2 past 60 degrees, {z0:.1f} to {z1:.1f} mm up, at x {m[0]:.0f} y {m[1]:.0f} from the middle")
PIC = r'''
import bpy, sys
from mathutils import Vector
a = sys.argv[sys.argv.index('--')+1:]; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.wm.stl_import(filepath=a[0]); o = bpy.context.object; sc = bpy.context.scene
co = [o.matrix_world@Vector(c) for c in o.bound_box]; lo = [min(c[i] for c in co) for i in range(3)]; hi = [max(c[i] for c in co) for i in range(3)]; D = max(hi[i]-lo[i] for i in range(3)); H = hi[2]-lo[2]
sc.render.engine = 'BLENDER_WORKBENCH'; sh = sc.display.shading; sh.light = 'STUDIO'; sh.show_cavity = True; sc.render.film_transparent = False; sc.render.resolution_x = sc.render.resolution_y = 600
cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'; cam.data.clip_end = 1e5
mid = Vector([(lo[i]+hi[i])/2 for i in range(3)])
V = [('front',(0,-1,.02),.5,1.15),('left',(-1,0,.02),.5,1.15),('right',(1,0,.02),.5,1.15),('back',(0,1,.02),.5,1.15),('below',(.1,-.7,-1),.5,1.2),('top',(0,-.3,1),.5,1.15),
     ('front low',(0,-1,.05),.15,.5),('front low from below',(.15,-1,-.7),.15,.5),('front middle',(.3,-1,-.2),.45,.5),('front high',(.2,-1,.1),.8,.5),('side low',(1,-.3,-.2),.15,.5),('back low',(.2,1,-.3),.15,.5)]
for i, (n, v, h, z) in enumerate(V):
    v = Vector(v).normalized(); f = Vector((mid.x, mid.y, lo[2]+H*h)); cam.data.ortho_scale = D*z; cam.location = f+v*D*4; cam.rotation_euler = (-v).to_track_quat('-Z', 'Y').to_euler()
    sc.render.filepath = f'{a[1]}/{i:02d}.png'; bpy.ops.render.render(write_still=True)
print('NAMES', '|'.join(v[0] for v in V))
'''
def pics(stl, folder, app=None):
    from PIL import Image, ImageDraw, ImageFont
    app = app or shutil.which('blender') or '/Applications/Blender.app/Contents/MacOS/Blender'
    if not os.path.exists(app): sys.exit('  no pictures: Blender not found. Add --blender <path>, or look at the model from every side in Bambu Studio')
    t = tempfile.mkdtemp(); open(t+'/p.py', 'w').write(PIC)
    r = subprocess.run([app, '-b', '-P', t+'/p.py', '--', os.path.abspath(stl), t], capture_output=True, text=True); names = [l for l in r.stdout.splitlines() if l.startswith('NAMES')]
    if not names: sys.exit('pictures failed: '+r.stdout[-500:]+r.stderr[-500:])
    os.makedirs(folder, exist_ok=True); f = ImageFont.load_default(26)
    for k, part in enumerate(('whole', 'close')):
        o = Image.new('RGB', (1800, 1200))
        for j in range(6): im = Image.open(f'{t}/{k*6+j:02d}.png').convert('RGB'); ImageDraw.Draw(im).text((12, 8), names[0][6:].split('|')[k*6+j], fill='white', font=f); o.paste(im, (600*(j % 3), 600*(j//3)))
        o.save(f'{folder}/look_{part}.png'); print('  picture:', f'{folder}/look_{part}.png')
if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('stl'); p.add_argument('--good'); p.add_argument('--pics'); p.add_argument('--blender'); a = p.parse_args()
    r = look(a.stl); show('THIS ONE: '+os.path.basename(a.stl), r)
    if a.good:
        g = look(a.good); show('CAME OUT WELL: '+os.path.basename(a.good), g); w = [f'{k} degree undersides went up {g[k]:.0f} -> {r[k]:.0f} mm2' for k in (45, 60, 75) if r[k] > g[k]*1.1+3]
        if r['plate'] < g['plate']*0.9: w.append(f"touches the plate less: {g['plate']:.0f} -> {r['plate']:.0f} mm2")
        print('  => '+('no riskier than the good one on these numbers' if not w else 'LOOK AT: '+'; '.join(w)))
    if a.pics: pics(a.stl, a.pics, a.blender)
