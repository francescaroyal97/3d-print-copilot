# Which tool for which design

| Making | Use | Why |
|---|---|---|
| Boxes, stands, trays, clips, anything with measurements or a fit | **OpenSCAD** | Every size is a number at the top of the file, so a fit is one edit away |
| Animals, faces, soft or rounded shapes | **Blender** | Sculpted curves. Script it in Python so it can be rebuilt |
| Text or a letter on a flat part | **OpenSCAD** | Real fonts. Thicken script with `offset(r = 0.4)`, because hairlines don't print |
| Finished-looking pictures of either | **Blender** | Real colors and light, so the picture matches the spools |
| A model someone else made | **Bambu Studio**, or Blender to change it | Check the license first |

## OpenSCAD habits
- Units are mm. Every size is a named setting at the top. Mark guesses with `// MEASURE`.
- One file, several parts: `part = "preview"` shows the assembly.
- Export: `openscad -o stl/name_part.stl -D 'part="lid"' name.scad`
- Starting gaps for PLA: 0.2 mm a side to slide or snap, 0.3 mm loose. Print a thin slice of the joint first.
- Walls at least 1.2 mm.

## Blender habits
- Run it without the window: `blender --background --python make.py`
- Check the face in one plain color as well as painted.
- Check that nothing starts in mid-air (`preflight.py` does this on the sliced file).
