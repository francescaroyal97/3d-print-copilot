---
name: setup
description: The intake interview for 3D Print Copilot. Use the first time someone uses it, when they say "set up my printer", "help me set up", "I got a new printer" or "change my profile", or when print-brief finds no finished private/printer_now.json.
---

# Setup: the intake

Everyone's printer, spools and experience are different, so nothing gets designed or printed until this is done. The questions take about five minutes, plus any downloads. **Getting them ready and confident is the main job of this kit.** Assume the person is new to printing.

**How to ask:** one question at a time, with choices to pick from when you can. "I don't know" is always fine: tell them where to look, or mark it unknown and move on. Never guess an answer for them.

**The order matters:** what they want to make decides which design tool they need, and that decides which apps to install. Don't install an app they won't use.

At any point, run `python3 <this skill's folder>/setup.py <their folder>` (`py` on Windows) to see a checklist of what's done and what's next. If they stop halfway, start again from the first empty box.

## 1. What they want to make, and how to design it
1. Ask which folder should hold their prints. Suggest the current one if it's empty or already about printing. Run setup.py on it. It makes `private/`, `prints/` and a short `CLAUDE.md`, and never overwrites those. If Python itself is missing, start with https://www.python.org/downloads/.
2. **What do they want to make first?** Write it in `private/about-me.md`.
3. **Help them choose how to design it.** Show these four, say which one you'd pick for their idea and why in one sentence, then let them choose. They can pick more than one.

| Choice | Good for | What it's like | Needs |
|---|---|---|---|
| **MakerWorld** (`makerworld`) | Common things | Find a model someone already made, and print it | A free Bambu account |
| **Claude 3D Builds** (`3d-builds`) | Trying an idea | Describe it in a Claude chat, turn it around, ask for changes, download the file | Claude Pro, Max or Ultra (beta). Nothing to install |
| **OpenSCAD** (`openscad`) | Things that have to fit | You talk to Claude here, and it writes the design with exact sizes you can change | A free app |
| **Blender** (`blender`) | Animals, faces, soft shapes | You talk to Claude here, and it sculpts. Slower, more back and forth | A free app, a big download |

   Not sure? Common thing: MakerWorld. Never designed anything: Claude 3D Builds. They can add another tool any day. More detail is in `docs/which-tool.md` in the `print-brief` skill.
4. Save it: `python3 <this skill's folder>/setup.py <their folder> --design-with openscad,blender`. From then on it only asks for the apps they need.

## 2. The apps
1. **Show the whole list first:** what they have, what's missing, what each one is for, and that they're all free. Everyone needs Bambu Studio (it gets a design ready and sends it to the printer) and the Python add-ons numpy and pillow (the file checks). OpenSCAD and Blender only if they chose them.
2. **Then get the missing ones, one at a time.** For each: say what it is, ask "Want me to install it?", and wait for a yes.
   - With a yes, run the exact `get it` command that setup.py printed. If their computer asks for a password, they type it, never you.
   - No `get it` line, or it fails? Give them the official page that setup.py printed, say which button to pick for their computer, and wait until they say it's done. Never download an app from anywhere else.
   - For the Python add-ons, run setup.py again with `--install`. It makes a `.venv` in their folder. Use that Python for the checks from then on.
   - Not now is fine. Say what they can't do until they have it, and go on.
3. **Open Bambu Studio once with them.** They pick their printer in its first-time setup, sign in themselves, and check that the printer shows under Device. If it doesn't, the printer and the computer usually aren't on the same Wi-Fi or account.
4. **Prove it works:** run setup.py again with `--test`. OpenSCAD and Blender each make a tiny cube. Don't go on while something they need still says MISSING or failed, unless they chose to skip it.
5. **Say how the pieces fit together,** in their words: they describe it, Claude or the design tool makes the shape, Bambu Studio turns the shape into layers, the printer prints them.

`private/software.json` now says which tools they chose and where each app is. Use those paths, because the short command names don't always work.

## 3. The printer
1. **Which printer?** It's on the front of the printer, and in Bambu Studio under Device.
2. **Nozzle size?** 0.4 mm unless they changed it.
3. **Which plate is on it?** The name is printed on the plate's edge (often Textured PEI).

Then run `python3 <this skill's folder>/setup.py <their folder> --printer "A1 mini" --nozzle 0.4 --plate "Textured PEI Plate"`. It checks the name against Bambu Studio's own list and saves the build size. If the name isn't found, it lists the ones that are.

## 4. What's loaded
4. **An AMS** (the box that switches between spools), or one spool at a time?
5. **For each spool:** color, and the exact name on its label. Without an AMS, keep only slot 1.

Fill in `slots` in `private/printer_now.json`, and list the other spools they own in `private/FILAMENT.md`.

## 5. About them
6. **How much printing have they done?** Never / a few prints / a lot.
7. **What style do they like?** Colors, finishes, words they use for it.
8. **Supports:** none / a few easy ones / don't mind?
9. **Where does the printer live?** Is there fresh air, and are there kids, pets or a bedroom nearby?
10. **Who presses Send?** They do, with step-by-step help (the default), or the assistant does after asking each time.

Fill in `private/about-me.md`.

## 6. Finish
1. Read their profile back in a few lines and ask if it's right.
2. Go through `docs/safety.md` in the `print-brief` skill with them. Match it to their answers. Keep it short, but don't skip it.
3. Run setup.py once more and show them the finished checklist. Every box should be ticked, or be something they chose to skip.
4. Suggest a first print that fits their experience: the test model already on the printer, then something small in one color.

Later, if they change printer, nozzle, plate, spools or computer, redo only that part.

Never type passwords or printer access codes, and never save them in these files.
