---
name: setup
description: The intake interview for 3D Print Copilot. Use the first time someone uses it, when they say "set up my printer", "help me set up", "I got a new printer" or "change my profile", or when print-brief finds no finished private/printer_now.json.
---

# Setup: the intake

Everyone's printer, spools and experience are different, so nothing gets designed or printed until this is done. The questions take about five minutes, plus any downloads. Assume the person is new to printing.

**How to ask:** one question at a time, with choices to pick from when you can. "I don't know" is always fine: tell them where to look, or mark it unknown and move on. Never guess an answer for them.

## 1. Folder and software
1. Ask which folder should hold their prints. Suggest the current one if it's empty or already about printing.
2. Run `python3 <this skill's folder>/setup.py <their folder>` (`py` on Windows). It makes `private/`, `prints/` and a short `CLAUDE.md`, and never overwrites those. It also lists which apps are here, and how to get each missing one. If Python itself is missing, start with https://www.python.org/downloads/.
3. **Show them the whole list first:** what they have, what's missing, what each app is for, and that all of them are free.

| App | What it's for | Need it? |
|---|---|---|
| Bambu Studio | Gets a design ready and sends it to the printer | Yes |
| Python add-ons (numpy, pillow) | The file checks | Yes |
| OpenSCAD | Boxes, stands, clips, anything that has to fit | Yes, to design your own |
| Blender | Animals, faces, soft shapes | Only for those. It's a big download, so it can wait |

4. **Then get the missing ones, one at a time, in that order.** For each: say what it is, ask "Want me to install it?", and wait for a yes.
   - With a yes, run the exact `get it` command that setup.py printed. If their computer asks for a password, they type it, never you.
   - No `get it` line, or it fails? Give them the official page that setup.py printed, say which button to pick for their computer, and wait until they say it's done. Never download an app from anywhere else.
   - For the Python add-ons, run setup.py again with `--install`. It makes a `.venv` in their folder. Use that Python for the checks from then on.
   - Not now is fine. Say what they can't do until they have it, and go on.
5. **Open Bambu Studio once with them.** They pick their printer in its first-time setup, sign in themselves, and check that the printer shows under Device. If it doesn't, the printer and the computer usually aren't on the same Wi-Fi or account.
6. **Prove it works:** run setup.py again with `--test`. OpenSCAD and Blender each make a tiny cube. Don't go on while something they need still says MISSING or failed, unless they chose to skip it.

`private/software.json` now says where each app is. Use those paths, because the short command names don't always work.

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
3. Read "Start here" in `docs/which-tool.md` and tell them which tool fits the first thing they want to make. If something else would do it better, say so.
4. Suggest a first print that fits their experience: the test model already on the printer, then something small in one color.

Later, if they change printer, nozzle, plate, spools or computer, redo only that part.

Never type passwords or printer access codes, and never save them in these files.
