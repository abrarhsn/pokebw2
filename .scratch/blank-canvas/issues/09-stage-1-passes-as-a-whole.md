# 09: Stage 1 passes as a whole

**What to build:** The blank canvas is finished and stays finished. The stage check runs in the build and passes for
Stage 1, so a stage that leaks or keeps vanilla content stops the build from now on. The spec's whole checklist is
played through in one sitting, from a new game. The steps for making a stage a blank canvas are written down, so that
the next stage follows them. Each open note of the spec is settled or carried forward.

**Blocked by:** 04, 06, 07, 08.

**Status:** ready-for-agent

- [ ] The build runs the stage check, and it passes for Stage 1.
- [ ] A stage that fails the check stops the build.
- [ ] The steps for making a stage a blank canvas are written in the repository's documentation: declaring the stage,
      disconnecting its zones, what to keep in a Pokémon Center, blocking the exit, and running the check.
- [ ] Each item under the spec's Further Notes is marked as settled, with what was found, or recorded as still open.
- [ ] `main` still builds with both SHA1s matching.

**For the user to confirm in the emulator**, from a new game on the `gauntlet` branch:

- [ ] A new game reaches free control standing in Aspertia, with no cutscene after the fly-over.
- [ ] The party holds the three starters, the player can run, and the menu shows the Pokémon entry.
- [ ] Every building of the stage can be entered and left.
- [ ] Walking the whole of each of the twelve zones starts nothing vanilla.
- [ ] The nurse heals the party and the PC works.
- [ ] The gate's NPC blocks the door to Route 19 and says its line.
- [ ] Route 19 cannot be reached on foot around the gate.
- [ ] Saving, resetting and continuing returns to the same place.
