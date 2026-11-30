# 07: The Pokémon Center is a blank canvas with a working nurse and PC

**What to build:** Aspertia's Pokémon Center keeps the two things every city stage needs and nothing else. The nurse
heals the party and the PC works, both declared again in the zone's Gauntlet files. The mart clerks are gone, since
healing items are not part of Gauntlet, and so is every other NPC, the vanilla tutorial and the Medal Rally's
characters.

Whether the nurse and the PC are global scripts or entries of the Pokémon Center's own vanilla script file is not
known yet, and it decides what the Gauntlet file must hold. The Pokémon Centers also load a script plugin for the
Medal Rally.

**Blocked by:** 05.

**Status:** ready-for-agent

- [ ] The zone is disconnected: its header names its Gauntlet script file and text bank, and its vanilla ones are
      unchanged.
- [ ] Its events hold only its warps, the nurse and the PC.
- [ ] The nurse and the PC work from the Gauntlet files or from global scripts on the stage check's allowed list.
- [ ] How the nurse and the PC are started in vanilla is written in this ticket's comments.
- [ ] Its map script table starts nothing, including the vanilla tutorial.
- [ ] The stage check of ticket 04, where it exists, reports nothing for this zone.
- [ ] The branch builds.

**For the user to confirm in the emulator:**

- [ ] The Pokémon Center can be entered and left.
- [ ] Talking to the nurse plays the healing through to its end.
- [ ] The PC opens, and a Pokémon can be deposited and withdrawn.
- [ ] Nobody else is inside, and walking around starts nothing.
