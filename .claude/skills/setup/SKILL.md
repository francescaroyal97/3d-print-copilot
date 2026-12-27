---
name: setup
description: The intake interview for 3D Print Copilot. Use the first time someone uses it, when they say "set up my printer", "help me set up", "I got a new printer" or "change my profile", or when print-brief finds no finished private/printer_now.json.
---

# Setup: the intake

Everyone's printer, spools and experience are different, so nothing gets designed or printed until this is done. It takes about five minutes. Assume the person is new to printing.

**How to ask:** one question at a time, with choices to pick from when you can. "I don't know" is always fine: tell them where to look, or mark it unknown and move on. Never guess an answer for them.

## 1. Folder and apps
1. Ask which folder should hold their prints. Suggest the current one if it's empty or already about printing.
2. Run `python3 <this skill's folder>/setup.py <their folder>` (`py` on Windows). It makes `private/`, `prints/` and a short `CLAUDE.md`, and never overwrites anything. It also shows which apps it found.
3. If an app is missing, give them the official link from the README. They install it themselves.
4. If numpy or pillow is missing, ask before installing. With a yes, run it again with `--install`. It makes a `.venv` in their folder. Use that Python for the checks from then on.

## 2. The printer
1. **Which printer?** It's on the front of the printer, and in Bambu Studio under Device.
2. **Nozzle size?** 0.4 mm unless they changed it.
3. **Which plate is on it?** The name is printed on the plate's edge (often Textured PEI).

Then run `python3 <this skill's folder>/setup.py <their folder> --printer "A1 mini" --nozzle 0.4 --plate "Textured PEI Plate"`. It checks the name against Bambu Studio's own list and saves the build size. If the name isn't found, it lists the ones that are.

## 3. What's loaded
4. **An AMS** (the box that switches between spools), or one spool at a time?
5. **For each spool:** color, and the exact name on its label. Without an AMS, keep only slot 1.

Fill in `slots` in `private/printer_now.json`, and list the other spools they own in `private/FILAMENT.md`.

## 4. About them
6. **How much printing have they done?** Never / a few prints / a lot.
7. **What do they want to make first,** and what style do they like?
8. **Supports:** none / a few easy ones / don't mind?
9. **Where does the printer live?** Is there fresh air, and are there kids, pets or a bedroom nearby?
10. **Who presses Send?** They do, with step-by-step help (the default), or the assistant does after asking each time.

Fill in `private/about-me.md`.

## 5. Finish
1. Read their profile back in a few lines and ask if it's right.
2. Go through `docs/safety.md` in the `print-brief` skill with them. Match it to their answers. Keep it short, but don't skip it.
3. Suggest a first print that fits their experience: the test model already on the printer, then something small in one color.

Later, if they change printer, nozzle, plate or spools, redo only that part.

Never type passwords or printer access codes, and never save them in these files.
