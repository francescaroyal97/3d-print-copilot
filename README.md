# 3D Print Copilot

A setup that helps you start 3D printing from scratch, with Claude Code and a Bambu Lab printer. I learned all of this myself, so you don't have to.

It gets to know your printer first, asks the right questions, checks the file before it goes to the printer, and remembers what past prints taught you. It's the setup I use for my own prints.

![How it works: install it, answer the setup questions, say what you want to make, check the file, then print and learn](assets/how-it-works.png)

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
/plugin marketplace add francescaroyal97/3d-print-copilot
```
```
/plugin install 3d-print-copilot@3d-print-copilot
```
Start a new session in the folder where you want to keep your prints, then type:
```
/3d-print-copilot:setup
```
That's the intake. It asks about your printer, nozzle, plate and spools, how much you've printed, and what you want to make. It won't check a print until it knows your printer. After that, just say what you want to make.

Got a new printer or spool later? Run setup again.

## Or copy the folder
```bash
git clone https://github.com/francescaroyal97/3d-print-copilot
cd 3d-print-copilot
python3 .claude/skills/setup/setup.py .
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

This is a personal project. It isn't made by or connected to Bambu Lab, Anthropic, GitHub or Microsoft.
