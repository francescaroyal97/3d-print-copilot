# 3D Print Copilot

Everything you need to get set up for 3D printing with Claude and a Bambu Lab printer. I worked out all of this myself, so you don't have to.

**It gets you ready:** which software you need, which design tool fits your idea (Blender, OpenSCAD, Claude 3D Builds or a ready-made model), and how it all connects to your printer. It walks you through it one step at a time, and shows you a checklist of what's done.

**Then it stays with you:** it asks the right questions before each print, checks the file, and remembers what past prints taught you.

![How it works: install it, answer the setup questions, say what you want to make, check the file, then print and learn](assets/how-it-works.png)

**On this page:** [What you need](#1-what-you-need) · [Choose a design tool](#choose-your-design-tool) · [Install](#2-install-it) · [Setup](#3-answer-the-setup-questions) · [Make something](#4-make-something) · [Print](#5-check-and-print) · [First prints](#your-first-prints) · [Problems](#if-something-goes-wrong) · [Feedback](#tell-me-how-it-went)

## 1. What you need
| | What | Why |
|---|---|---|
| ☐ | A Bambu Lab printer, on your Wi-Fi | Other brands would need changes |
| ☐ | A spool of PLA | The easiest plastic to start with |
| ☐ | A free Bambu Lab account | To send prints from your computer |
| ☐ | [Claude Code](https://code.claude.com/docs), with a paid Claude plan or API credits | It runs this kit |
| ☐ | [Python 3](https://www.python.org/downloads/) | Runs the setup and file checks. Many computers already have it |
| ☐ | [Bambu Studio](https://bambulab.com/en/download/studio) (free) | Gets designs ready and sends them to the printer |
| ☐ | One design tool, from the list below | To make the shape |

**You don't have to sort this out alone.** Setup checks what's on your computer, explains what each app is for, and offers to install what's missing, one at a time.

I've only used it on a Mac, with a Bambu Lab P2S and an AMS (the box that switches between spools). It should work with other Bambu printers, with or without an AMS. Windows is untested.

### Choose your design tool
Setup asks what you want to make, suggests one of these, and you choose. You only install what you picked, and you can add another later.

| Tool | Pick it for | What it's like | To install |
|---|---|---|---|
| [MakerWorld](https://makerworld.com) | Something common, like a hook or a planter | Someone has probably made it already. Find it and print it | Nothing |
| [Claude 3D Builds](https://support.claude.com/en/articles/19151300-get-started-with-claude-3d-builds) | Trying an idea | You describe it in a Claude chat and download the file. In beta on Pro, Max and Ultra plans | Nothing |
| [OpenSCAD](https://openscad.org/downloads.html) | Something that has to fit, like a box, stand or clip | You talk to Claude, and it writes the design. Every size is a number you can change | A free app |
| [Blender](https://www.blender.org/download/) | An animal, a face or a soft shape | You talk to Claude, and it sculpts. Slower, with more back and forth | A free app, a big download |

**How the pieces fit:** you say what you want → Claude or the design tool makes the shape → Bambu Studio turns it into layers → the printer prints it.

**Claude 3D Builds and this kit work together.** Design it there, open the file in Bambu Studio, then check it here for your printer and spools before you print.

**Other kits may suit you better for some jobs.** I haven't tested these:
- A figurine from a photo or description: [Bambu Studio AI](https://github.com/heyixuan2/bambu-studio-ai) or [Print Studio](https://github.com/KvashaIhor/print-studio)
- Working out why a print failed: [3d-printing-skills](https://github.com/himanshusaleria/3d-printing-skills)

## 2. Install it
Open Claude Code and type these one at a time:
```
/plugin marketplace add francescaroyal97/3d-print-copilot
```
```
/plugin install 3d-print-copilot@3d-print-copilot
```

## 3. Answer the setup questions
Make a new folder for your prints, start a new Claude Code session in it, and type:
```
/3d-print-copilot:setup
```
One question at a time, and "I don't know" is fine:
1. **What do you want to make first?** It suggests a design tool, and you choose.
2. **Your apps.** It shows what you have and what's missing, offers to install what you need, and tests that it works. Nothing is installed without your yes.
3. **Your printer.** Which one, which nozzle and plate, and what's loaded.
4. **You.** How much you've printed, what style you like, and where the printer lives.

You can always see what's done and what's next:
```
Your setup:
  [x] Say what to make first
  [x] Choose how to design: OpenSCAD
  [ ] Get the apps, still missing or not working: OpenSCAD
  [ ] Turn on the file checks
  [ ] Say which printer it is
```
Stopped halfway, or got a new printer or spool? Run setup again and it picks up from there.

## 4. Make something
Say what you want in your own words:
- "I want a stand for my headphones."
- "Make a small box with a lid for my earrings."
- "I found this model on MakerWorld. Will it print well?"
- "Do I need supports for this?"

It asks which side will show, whether you're OK with supports, which colors, and how long you have. Then it shows you the whole design, and you say what to change.

## 5. Check and print
1. Say **"I'm ready to print."** You'll see how long it takes, how much filament it uses, where the supports go and what could go wrong.
2. It checks the file for the wrong printer, nozzle, plate, color or filament, and for parts that would start in mid-air. If it says **DO NOT SEND YET**, fix that first. It also looks at close-ups from 12 sides and compares the shape with your last good print.
3. Nothing is sent without your yes. Watch the first layer.
4. Afterwards, say how it came out. It adds what you learned to your own list.

It can't promise a good print. It catches the mistakes it knows about.

## Your first prints
1. Something already on the printer, like the Benchy boat. It shows that the printer works.
2. Something small in one color.
3. Something you designed. Print a thin test piece first if parts need to fit.

Read the [safety page](.claude/skills/print-brief/docs/safety.md) before the first one. New words are in the [word list](.claude/skills/print-brief/docs/words.md).

## If something goes wrong
- **A print failed or looks wrong:** tell it what you see and share a photo. It looks up how other people solve that problem, shows you where the advice comes from, and changes one thing at a time. The common ones are in the [problem guide](.claude/skills/print-brief/docs/fixing-problems.md).
- **It's printing the wrong color, or a part came loose:** pause it, then ask what to do.
- **The power went out:** don't press Resume. Look at the print first.
- **`/3d-print-copilot:setup` isn't found:** start a new Claude Code session.
- **The file check won't run:** say "help me set up the file checks". It needs two small Python add-ons.
- **Something else:** [tell me what happened](https://github.com/francescaroyal97/3d-print-copilot/issues/new/choose).

## Tell me how it went
Stuck, confused, or have an idea? **[Send me feedback here](https://github.com/francescaroyal97/3d-print-copilot/issues/new/choose).** Pick a short form and say it in your own words. "I didn't understand step 3" is useful.

You need a free GitHub account, and what you write is public. Leave out names, addresses and anything from your `private/` folder.

## What stays private
`private/` and `prints/` stay on your computer. If your folder uses git, they're left out of it, so back them up yourself.

## Prefer to copy the folder?
Do this instead of steps 2 and 3:
```bash
git clone https://github.com/francescaroyal97/3d-print-copilot
cd 3d-print-copilot
python3 .claude/skills/setup/setup.py .
```
On Windows, use `py` instead of `python3`. Then open the folder in Claude Code and say "help me set up". Copy it once: every print gets its own folder inside `prints/`.

## License
MIT: use it, change it, share it. Models you download from other people keep their own licenses.

This is a personal project. It isn't made by or connected to Bambu Lab, Anthropic, GitHub or Microsoft.
