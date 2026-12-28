# Which tool for which design

`design_with` in `private/software.json` says which tools they chose during setup. Start from those. If another one fits the idea better, say why and offer to add it (`setup.py --design-with`).

## Start here
| They want | Use | Why |
|---|---|---|
| A common thing (phone stand, hook, planter) | **[MakerWorld](https://makerworld.com)** first | Someone has probably made and tested it. Check the license |
| To see an idea quickly, with nothing to install | **[Claude 3D Builds](https://support.claude.com/en/articles/19151300-get-started-with-claude-3d-builds)** | Made in a Claude chat: describe it, change it, download a 3MF. In beta on Pro, Max and Ultra |
| Boxes, stands, trays, clips, anything with a fit | **OpenSCAD** | Every size is a number at the top of the file, so a fit is one edit away |
| Text or a letter on a flat part | **OpenSCAD** | Real fonts. Thicken script with `offset(r = 0.4)`, because hairlines don't print |
| Animals, faces, soft or rounded shapes | **Blender** | Sculpted curves. Script it in Python so it can be rebuilt |
| Finished-looking pictures | **Blender** | Real colors and light, so the picture matches the spools |
| To change a model someone else made | **Bambu Studio**, or Blender for bigger changes | Check the license first |

Whatever made the design, it comes back here for the brief and the file check before it prints.

**Claude 3D Builds or this?** 3D Builds is quicker to start. This knows their printer, spools and past mistakes, and keeps the files on their computer. They work together: download the 3MF from 3D Builds, slice it in Bambu Studio, then check it here.

**When another kit fits better,** say so. These are other people's projects, and we haven't tested them:
- A figurine from a photo or a description: [Bambu Studio AI](https://github.com/heyixuan2/bambu-studio-ai) or [Print Studio](https://github.com/KvashaIhor/print-studio)
- Working out why a print failed, from a photo: [3d-printing-skills](https://github.com/himanshusaleria/3d-printing-skills)

Look at what a kit asks for before installing it, and never give it a printer access code without the person's yes.

## OpenSCAD habits
- Units are mm. Every size is a named setting at the top. Mark guesses with `// MEASURE`.
- One file, several parts: `part = "preview"` shows the assembly.
- Use the app paths in `private/software.json` if `openscad` or `blender` isn't found as a command.
- Export: `openscad -o stl/name_part.stl -D 'part="lid"' name.scad`
- Starting gaps for PLA: 0.2 mm a side to slide or snap, 0.3 mm loose. Print a thin slice of the joint first.
- Walls at least 1.2 mm.

## Blender habits
- Run it without the window: `blender --background --python make.py`
- Check the face in one plain color as well as painted.
- Check that nothing starts in mid-air (`preflight.py` does this on the sliced file).
