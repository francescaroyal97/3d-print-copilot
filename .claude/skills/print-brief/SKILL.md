---
name: print-brief
description: A before-you-print conversation. Use before designing any new 3D print, and again before sending any print to the printer - "I want to print...", "new design", "let's make a...", "ready to send", "do I need supports?", "how long will it take?", or a MakerWorld model to print. Settles supports, colors, filament and time first, shows what the supports look like, checks the sliced file, and logs what was learned after.
---

# Print brief

Goal: no surprises. Before plastic moves, the person knows what it looks like, whether it has supports, how they come off, how long it takes and why.

**First, find their folder** (the one with `private/`). If there's no `private/printer_now.json`, or its printer still says CHANGE ME, **stop and run the `setup` skill.** Don't assume a printer, plate, spool or AMS. Then read:
- `private/printer_now.json`: their printer, nozzle, plate, build size and spools. Keep parts about 10 mm smaller than the build size.
- `private/software.json`: which apps they have, and where. If the job needs one that's missing, offer the `setup` skill's software step first.
- `private/about-me.md`: their experience, taste and home. It wins over the defaults here.
- `LESSONS.md` next to this file (the starter lessons) and `private/LESSONS.md` (theirs).
- `docs/which-tool.md` before starting a design, `docs/bambu-studio.md` before opening or sending a file, `docs/safety.md` before a first print, `docs/fixing-problems.md` when something goes wrong, `docs/words.md` for plain words.

`tools/` means the folder next to this file. Use the Python in their `.venv` if there is one.

## Always
- **Ask before every send, resume, stop, heating, calibration, firmware or printer-setting change,** and before buying or downloading anything. One yes covers one print. "Looks good" about a design is not a yes to print.
- **Pausing is the one thing you may do without asking.** Wrong color or going wrong: pause at once, then say so.
- **After a power cut, never press Resume.** A person looks at the printer first (`docs/safety.md`).
- **Look at the preview yourself** before saying a design is done.
- Explain slicer steps in plain words, one at a time.
- Each print gets a folder, `prints/<name>/`: the source file, `stl/`, `renders/`, `print_files/` and a short `README.md` with a print log.

## 1. Before designing: ask only what isn't already clear (one short round)
- **What is it for, and which side shows?** Supports and seams go on the side nobody sees.
- **Supports:** none / a few easy ones / don't mind. Default: none. If the shape needs them, say which part, and what would change to avoid them.
- **Colors:** one, or several? Say the cost: every swap adds time and wasted filament. A small one-color otter took 52 min and 8 g. In three colors it was 4 h 20 min and 62 g.
- **Filament:** what's loaded (`private/printer_now.json`, `private/FILAMENT.md`). Matte PLA hides layer lines but shows pale scars where supports snap off.
- **When is it needed,** and will someone be home while it prints?

## 2. Try to remove the need for supports, in this order
1. Turn it so the flat or hidden side is down.
2. Change the shape: slopes of 45° or steeper, round arches instead of flat shelves, limbs resting on the body.
3. Split it into two pieces that glue or snap together.
4. Built-in supports that touch in as few, as small and as hidden places as possible.
5. Slicer supports (tree for figures, normal for flat undersides), with the gap to the model checked.

Built-in supports, learned the hard way:
- **Fewest touch points, on the hidden side,** one per part if possible. Never fused to a side that shows.
- **Start touch points at 2 to 3 mm wide.** 0.9 mm let go. 2.8 mm held.
- **Several thin legs beat one post.** A single 2.8 mm post snapped. Three legs leaning together with a ring between them stood firm.
- **Join the feet with a flat strip on the plate,** so no foot lifts alone. Keep it 1 mm or more from the model.
- Put the legs in front or outside, with 1 mm or more of air to the model, so a cutter fits.
- Keep grooves and fine lines away from the touch point, or the edge comes out ragged.
- **Unsure? Print just the tricky bit first,** with two or three sizes side by side.
- **Could the support be part of the design?** Something the character holds that reaches the plate never needs removing.

Shape and surface:
- **Layer lines show most on faces and nearly level tops.** Use 0.08 mm layers there, and don't change layer height in the middle of a face.
- **Undersides:** cut a flat seat on the plate rather than curving down onto supports.
- **Faces:** check them in one plain color as well as painted. Keep edges and lines 1.5 mm or more from the eyes.
- **Color changes:** split the model so each piece is one color, and stack colors by height.

Not proven yet, so say so if you suggest it: a brim gap of 0.2 mm so it peels off small feet more easily, and PETG as the thin layer between a support and a PLA model.

## 3. Show the full set
After **every** design change, export the whole assembly as one view-only STL (`<name>_FULL_SET_view_only.stl`), open it for them, and show preview pictures. It's for checking the design, never for printing. **Close the older preview windows first,** so only the current version is on screen.

Then look for what the pretty pictures hide: run `python3 tools/final_check.py <model_as_printed.stl> --good <the last version that printed well.stl> --pics <folder>` (leave out `--good` the first time). It compares steep undersides and plate contact, and saves plain gray close-ups from 12 sides. **Look at every one:** toes, fingers, supports, underside. Measure support touch points on the model itself, and compare them with the last good print.

## 4. The brief: show this before sending, every time
Send two pictures: **finished**, and **on the plate with its supports**. Then:

| | |
|---|---|
| Supports | none / where, how many touch points, on which side |
| How they come off | tool and order, about how many minutes |
| Marks to expect | where, and whether they show |
| Time and filament | from the sliced file, never guessed. Say when it would finish |
| What drives the time | the biggest two: layer height, size, color swaps, slow walls |
| Faster or nicer option | one alternative with its real time, if there is one |
| Colors and slot | from the preflight below |
| Main risk | what could fail, and when to look at it |

Wait for a clear yes, or a change.

## 5. Sending: every step, every time
1. Update `private/printer_now.json` if a spool or the plate changed.
2. Run `python3 tools/preflight.py <file.3mf> <slots>` (for example `1,3`; just `1` without an AMS). **"DO NOT SEND YET" means stop.** It can't judge whether a support is strong enough or how the face looks.
3. In Studio, the time must match the brief. If you slice again or change a setting there, export and run preflight again.
4. In the Send window, read each slot out: "white, slot 2". Studio matches the **filament name on the slot's label first and the color last**, so it can pick the wrong color. Bed leveling on. It remembers the last print's choices.
   - Label plain PLA spools with the same name the file uses (Generic PLA). **Never label a different material as PLA:** it would print at the wrong temperature. Bambu spools with a chip label themselves, so change the file's filament instead.
5. Look at the plate: empty, clean, and flat against its stops.
6. Whoever pressed Send **watches until the filament has loaded and confirms the slot.** If the assistant sent it, that's the assistant's job.

## 6. While it prints
- Look after the first layer, and when it reaches the first supported part.
- **If anyone touched the plate during a pause, check that it's straight before resuming.** Compare it with an earlier camera picture.
- Wrong color isn't always a lost print: check which layer is the first one that shows, then swap the spool (steps in `LESSONS.md`).

## 7. When something goes wrong
Pause if it's still printing. Then follow `docs/fixing-problems.md`: say what you see, look up how other people solve it, open the sources, say how sure they are, and change one thing at a time. Do this before redesigning.

## 8. After: two questions, then write it down
"What bugged you?" and "how did the supports come off?" Put the answer in the print's log **and add a row to `private/LESSONS.md`**. The starter `LESSONS.md` gets replaced by updates, so don't write there.
