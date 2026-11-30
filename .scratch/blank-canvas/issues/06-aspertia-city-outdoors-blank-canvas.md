# 06: Aspertia City's outdoor zone is a blank canvas

**What to build:** The town the player spawns in holds nothing vanilla. No NPC, sign, trigger, item ball, hidden item
or map script remains, so nobody stops, follows or talks to the player, and walking anywhere starts nothing. Every
door still opens: the seven warps to the gate, the houses and the Pokémon Center are kept. The stage's edge is real:
Route 19 lies directly north of the city in the overworld, and the player must not be able to walk there around the
gate.

The C code starts some of this zone's scripts by number within its script file, so with the header pointing at the
Gauntlet file those numbers mean other scripts. The post-credits ending is one known case.

**Blocked by:** 05.

**Status:** ready-for-agent

- [ ] The zone is disconnected: its header names its Gauntlet script file and text bank, and its vanilla ones are
      unchanged.
- [ ] Its events hold only its seven warps.
- [ ] Its map script table starts nothing.
- [ ] The stage check of ticket 04, where it exists, reports nothing for this zone.
- [ ] Every place where the C code starts one of this zone's scripts by number is listed in this ticket's comments,
      and none of them can run a wrong script from inside Stage 1.
- [ ] Whether the terrain's collision closes the border with Route 19 is checked in the data, and the finding is
      written in this ticket's comments. If the border is open, closing it is raised with the user before any map is
      changed.
- [ ] The branch builds.

**For the user to confirm in the emulator:**

- [ ] Walking the whole town starts nothing vanilla, and no NPC, sign or item is in it.
- [ ] Every door opens: the gate, the Pokémon Center and each house.
- [ ] Route 19 cannot be reached on foot around the gate.
