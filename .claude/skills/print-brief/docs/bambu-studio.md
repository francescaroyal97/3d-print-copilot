# Using Bambu Studio

Tested on a Mac with Bambu Studio 2.9 and a P2S with an AMS. Menus can differ a little on yours.

## Once
1. Install Bambu Studio and sign in yourself. Your printer appears under **Device**.
2. Got an AMS? On the Device tab, click the pencil on each slot. Set the filament name your files use (Generic PLA for plain PLA) and the spool's color. Bambu spools with a chip fill this in themselves. Never label another material as PLA.
3. Copy what each slot says into `private/printer_now.json`. No AMS? Describe the one loaded spool as slot 1.

## Turn a shape into a print file (slicing)
1. Open the STL or 3MF in Bambu Studio.
2. At the top left, choose your printer, nozzle and plate. Under Project Filaments, choose the filament you'll use.
3. Turn the object so its flat side is down (**Lay on face**).
4. Press **Slice plate**, then drag the slider on the right and look through the layers.
5. Save the sliced file: **File > Export > Export plate sliced file**.
6. Run `preflight.py <file.3mf> <slots>` on it.

An assistant can slice from the command line instead (`--slice 0 --export-3mf out.3mf`, with full settings files). Then run `keep_settings.py <file.3mf>`, or Studio drops the custom settings when it opens the file.

## Every print
1. Open the checked file and compare the time. If you slice it again or change anything, export it and run preflight again.
2. Press **Print plate**. Read every slot aloud and fix any that's wrong. Check bed leveling: Studio remembers the last print's choice.
3. Send, then watch until the right color has loaded and the first layer is down.

## Letting an AI assistant do the clicking
- It needs your permission to control Bambu Studio on your computer.
- One yes covers one print. Say yes to each send yourself.
