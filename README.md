# Print harness

This is how I design and print things with Claude Code. It asks the right questions first, checks the file before it goes to the printer, and remembers what past prints taught me.

It's made for beginners. I am one too.

## What it does
- Asks which side shows, whether you're OK with supports, which colors, and how long you have.
- Shows you the whole design before anything prints.
- Checks a sliced file before you send it: the right printer, colors, filament and settings, and nothing starting in mid-air.
- Keeps a list of lessons. Yours stay on your computer.

## Before you start
| You need | For |
|---|---|
| [Claude Code](https://code.claude.com/docs) | Everything |
| [Bambu Studio](https://bambulab.com/en/download/studio) | Getting designs ready and sending them |
| [Python 3](https://www.python.org/downloads/) | The file checks |
| [OpenSCAD](https://openscad.org/downloads.html) | Designing boxes, stands and clips |
| [Blender](https://www.blender.org/download/) (optional) | Animals, faces and soft shapes |

I've only tested it on a Mac, with a Bambu Lab P2S and an AMS (the box that switches between spools). The file checks should work for other Bambu printers, with or without an AMS. Windows is untested. Other brands would need changes.

## Install it (easiest)
In Claude Code, type these one at a time:
```
/plugin marketplace add francescaroyal97/print-harness
```
```
/plugin install print-harness@print-harness
```
Start a new session in the folder where you want to keep your prints, then type:
```
/print-harness:print-setup
```
It asks about your printer one question at a time and makes your private folder. After that, just say what you want to make.

## Or copy the folder
```bash
git clone https://github.com/francescaroyal97/print-harness
cd print-harness
python3 .claude/skills/print-setup/setup.py .
```
On Windows, use `py` instead of `python3`. Then open the folder in Claude Code and say "help me set up". Copy it once: every print gets its own folder inside `prints/`.

## Your first prints
1. Something already on the printer, like the Benchy boat. It shows that the printer works.
2. Something small in one color.
3. Something you designed. Print a thin test piece first if parts need to fit.

Read the [safety page](.claude/skills/print-brief/docs/safety.md) before the first one. New words are in the [word list](.claude/skills/print-brief/docs/words.md).

## What stays private
`private/` and `prints/` stay on your computer. If your folder uses git, they're left out of it, so back them up yourself.

## License
MIT: use it, change it, share it. Models you download from other people keep their own licenses.
