---
name: print-setup
description: First-time setup for the print harness. Use when someone has just installed it, says "set up my printer", "help me set up", or when print-brief can't find private/printer_now.json.
---

# Print setup

Assume the person is new to printing. One question at a time, in plain words.

1. **Ask which folder** should hold their prints. Suggest the current one if it's empty or already about printing.
2. **Run the setup script** next to this file: `python3 <this skill's folder>/setup.py <their folder>` (`py` on Windows). It makes `private/`, `prints/` and a short `CLAUDE.md`, and never overwrites anything.
3. **If it says numpy or pillow is missing,** ask before installing. With a yes, run it again with `--install`: it makes a `.venv` in their folder. From then on, run the checks with that Python.
4. **Fill in `private/about-me.md` and `private/printer_now.json` with them:**
   - The exact printer name, as Bambu Studio shows it (`P2S`, `P1S`, `A1`, `A1 mini`).
   - An AMS or not. Without one, keep only slot 1 and describe the spool that's loaded.
   - For each spool: color, and the filament name on its label.
   - How much they know, and what they like.
5. **Go through `docs/safety.md`** (in the `print-brief` skill) with them. Keep it short, but don't skip it.
6. **Suggest a first print:** the test model already on the printer, then something small in one color.

Never type passwords or printer access codes, and never save them in these files.
