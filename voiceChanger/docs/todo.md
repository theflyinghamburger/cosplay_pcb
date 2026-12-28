# To do

Saved 2026-12-27. Nothing here has been started. The board is Rev 0.7, not ordered, and nothing has been tested on hardware.

## Needed from you

- [ ] Photos and measurements of the SuperMini, amplifier and mic modules. All sizes so far come from published drawings.
- [ ] Speaker model and size, so a mount can be designed.
- [ ] Power bank model. Aim for 5 V, 3 A, with a short, thick cable.
- [ ] Is the inside of the mask flat or curved where the mic holder goes?

## Proposed changes, awaiting your go-ahead

- [ ] **Hold the button for 1 second to mute.** Today muting can take three presses. Firmware only.
- [ ] **Cap the volume at 90 %.** Costs about 0.6 dB and keeps estimated current peaks (about 1.9 A in total at 100 %) further below the 2 A limit. Firmware only.
- [ ] **Firmware updates over Wi-Fi.** Must be protected by a password. Check flash space first: the firmware already fills 77 % of its 1.25 MB slot. Firmware only.
- [ ] **Static protection on the mic and button lines.** Changes the board, so do it **before ordering**. Then repeat the ERC, DRC and case checks, and export `board.step` again.

## Before ordering

- [ ] Do the "Before ordering boards" part of `bringup-checklist.md`, including the 1:1 paper fit check and a test print of the case and mic holder.
- [ ] Then export and review Gerbers. None exist yet, on purpose.

## Known risks to test

- [ ] 3 ohm is below the amplifier's published 4 ohm minimum: run the 10-minute heat test in the closed case and pouch.
- [ ] Feedback howl will probably limit loudness before power does: keep the speaker facing away from the mask.
- [ ] A short in the mic cable would probably reset the board. There is no protection against it.
- [ ] The button now runs in the audio task so a dropped phone cannot block it. It compiles but is untested on hardware: turn off the phone's Wi-Fi while using the page, and check that the button still responds.
- [ ] The amplifier's screw terminal clears the lid by only about 0.6 mm, if it is 8.8 mm tall.
