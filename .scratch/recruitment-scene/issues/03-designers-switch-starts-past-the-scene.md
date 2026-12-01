# 03: The designer's switch starts a new game past the scene

**What to build:** The designer starts a new game for every change tried in the emulator, and the Recruitment scene
would stand in front of each one. A flag of the configure step, which `./melon-run.sh` passes through as it does
every other, builds a ROM whose new game starts in the bedroom with control, in exactly the state the scene leaves
behind: the scene's state at "went willingly", nothing of the scene left in the house or the city, the real clock.
The flag is off by default, so a ROM built without it plays the scene. There is no skip inside the game.

"Exactly the state the scene leaves" is the point: one state to keep right, and testing past the scene sees what a
player sees. As tickets 04 to 07 add flags and actors to the scene, whatever the scene's end sets, the switch sets
too, from the same place, so the two cannot drift apart.

**Blocked by:** 02.

**Status:** ready-for-agent

- [ ] The configure step accepts the flag and rejects nothing it accepted before.
- [ ] A ROM built with the flag starts a new game in the bedroom with control, the scene's state at "went willingly".
- [ ] A ROM built without the flag plays the scene, and the two builds do not overwrite each other's meaning: which
      one a ROM is can be told from how it was built.
- [ ] What the scene's end sets and what the switch sets come from one place.
- [ ] The built-data test of ticket 02 still passes on the default build.
- [ ] The run script's own help says the flag exists and what it is for.
- [ ] The branch builds with no compiler warnings, with the flag and without it.

**For the user to confirm in the emulator:**

- [ ] `./melon-run.sh` with the flag: after the name entry, the bedroom, with control at once.
- [ ] `./melon-run.sh` without it: the scene plays.
