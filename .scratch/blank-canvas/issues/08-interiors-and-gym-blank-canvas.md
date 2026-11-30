# 08: The eight interiors and the gym are blank canvases

**What to build:** The remaining nine zones of Stage 1, Aspertia's eight interiors and its gym, are empty rooms with
working doors. Each can be entered and left, and holds no NPC, sign, trigger, item or map script. None of them has
anything to keep. The gym's trainers and leader go too: the gym stays empty until its required trainers and boss are
designed.

The same mechanical change nine times, with the command of ticket 05.

**Blocked by:** 05.

**Status:** ready-for-agent

- [ ] Each of the nine zones is disconnected: its header names its Gauntlet script file and text bank, and its vanilla
      ones are unchanged.
- [ ] Each zone's events hold only its warps.
- [ ] No zone's map script table starts anything.
- [ ] Every warp of the nine zones still leads to a zone of Stage 1.
- [ ] The stage check of ticket 04, where it exists, reports nothing for these zones.
- [ ] The branch builds.

**For the user to confirm in the emulator:**

- [ ] Each of the eight interiors can be reached, entered and left by the door it was entered by.
- [ ] The gym can be entered and left.
- [ ] All nine are empty, and walking around in them starts nothing.
