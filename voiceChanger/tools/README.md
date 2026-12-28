# Work scripts

Kept from the design session so later changes don't start from zero. They are not polished: several contain fixed paths to a temporary folder (`/tmp/claude-1000/...`) and an extracted copy of KiCad 10 that may be gone. Fix those paths before running them.

- `sch.py`, `pcb.py`: generate the schematic and board. **They overwrite the files in `hardware/`**, including any edits made in KiCad.
- `check.sh`: rebuilds the board (so it overwrites too), then runs ERC and DRC and renders images.
- `meta.json`: data `sch.py` passes to `pcb.py`. `review.py`: board measurements. `insp.py`: lists the parts in a STEP file.
- `swing.py`: checks that the lid closes past the amplifier. `miccheck.py`: mic holder fit.
- `test.cpp`: tests of the audio and button code. `mock.py`, `pagetest.py`: test of the phone page.
