# Starter lessons

From real prints on a P2S, mostly in PLA. Your own go in `private/LESSONS.md`.

| Print | What happened | Rule |
|---|---|---|
| Sleeping cat figure | Top looked stepped, underside squiggly, bits of support stuck to the plate | 0.08 mm layers where a surface is nearly level. A flat seat where it lies. Real feet on the plate instead of supports |
| Same | Bambu Studio silently dropped the custom settings | After slicing from the command line, run `keep_settings.py`, then compare Studio's time with the brief |
| Pocket otter, 1st | A thin post under a paw snapped, and the paw printed into the air | No lone thin posts. Look at the camera when the print reaches the first supported part |
| Pocket otter, 2nd | Success, but the supports scarred the belly | Fewest touch points, on the hidden side |
| Same, close up | The muzzle edge ran into the eyes | Check faces in one plain color: painted previews hide edges |
| Pocket otter, 3rd | A paw came off its 0.9 mm touch point | A part that starts on a support needs a wide enough touch point. Print a small test of that part first |
| Pocket otter, 4th | 2.8 mm touch points held both paws. Layer lines showed across the face, and the brim stuck to the feet | Same thin layers over the whole face. Fine lines stop before the touch point |
| Pocket otter, 5th, before printing | Jagged toes that the color pictures hid. A reshaped paw had fused to its support, and preflight said OK | Look at plain gray close-ups of every side, and measure the supports again after any shape change |
| Same | A rebuild quietly went back to an old, smaller touch point | Write a proven size into the design itself, and compare with the last good print before sending |
| Pocket otter, 5th | Success: both paws held, face, arms and toes clean. A 0.2 mm brim gap still left a thin rim around the feet | Give small feet a 0.4 mm slanted bottom edge so leftover brim hides (not proven yet) |
| Same | The chin was cut as one flat slant to avoid supports, and it looked awkward from below | Curve it: gentler at the bottom, steeper higher up, and rounded sideways. Look at faces from below too |
| Same | Fine hairs at the chin and armpits | Dry the spool before changing any settings |
| Same | No photo with the stands on, and timelapse was off | Ask for a photo on the stands before they come off, or offer timelapse in the brief |
| Color otter, timed only | One 3-color otter 4 h 29 min, four on one plate 6 h 34 min, same 100 or so swaps | Swaps are per layer, not per piece: print color pieces together, and don't use very thin layers where colors change |
| Same | Three colors with thin layers failed to slice until the waste tower was moved in from the back edge | Place the waste tower with room to grow |
| Small panels | Loaded the wrong color, and it ran to layer 13 | Wrong color: pause first, then talk |
| Same | Lying on its back, the hidden layers print first | A color swap before the first visible layer can still save it |
| Two-color panels | Studio picked red for white although the colors matched | Studio matches the filament name first, color last. Check every slot in the Send window |
| Big overnight plate | A power blip froze it at 10 %. Studio still said "Printing". Resume pushed plastic out in one spot | After a power blip, never press Resume first. Look at the printer. If the printer says "step loss", start over |
| Ribbed bowl | The plate slipped while the print was paused | Compare the camera with an earlier picture before resuming |
| Same | A small screw hole underneath was a surprise | Say what the underside looks like before sending |

## Changing color in the middle of a print
1. Pause, unload, and put the new spool in the **same slot**. PLA for PLA only.
2. The label can't be changed while it's paused, and Load may be greyed out. Both are fine.
3. With the person's OK, press Resume. The printer loads the new spool and flushes the old color.
4. Watch the first new lines on the camera.
5. When the print is done, fix the slot label and `private/printer_now.json`.
