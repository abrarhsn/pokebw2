# 17: Every zone passes as a whole

**What to build:** The work is finished and stays finished. The reachability check runs in the build beside the
stage check, so from now on a place that drops out of reach stops the build, as a zone that regains vanilla content
already does. The built data is checked once across all 615 zones, the documents say how things now stand, each open
note of the spec is settled or carried forward, and the user plays the result in one sitting.

**Blocked by:** 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16.

**Status:** ready-for-agent

- [ ] The reachability check passes on the real tree: every zone is reachable from where a new game starts, or is on
      the out-of-reach list with its reason.
- [ ] The build runs the reachability check, and a zone that cannot be reached stops it. A trial is written in this
      ticket's comments: what was broken, what the build printed, and that it built again once restored.
- [ ] The built events archive, dumped back, shows across all 615 zones no NPC other than the nurses, the boulders
      and the travel NPCs, and no background event, trigger or map script that is not part of travelling.
- [ ] Every global script that a kept event runs is on the allowed list with what it is kept for.
- [ ] The stage document says what a blank canvas is now, what is already done for every zone, how travel is kept,
      and what the two checks test.
- [ ] The corrections to ticket 06 of `.scratch/blank-canvas/` are written there: the whiteout's script 2 belongs to
      Nuvema Town's respawn and not the League's, and the Abyssal Ruins' table holds global script numbers.
- [ ] Each item under the spec's "Still to settle" is marked settled, with what was found, or recorded as still
      open.
- [ ] The oddities the spec leaves as they are were looked at once in the built game's data and are listed in this
      ticket's comments as they now stand: the Plasma Frigate's boarding warps, Victory Road's badge gates, Route 10
      and the Day Care.
- [ ] The branch builds with no compiler warnings, checked on every file, and the tools' tests pass.
- [ ] Nothing was pushed to `main`.

**For the user to confirm in the emulator**, in one sitting from a new game:

- [ ] Walk out of Aspertia's gate to Route 19, with no wild battle in the grass.
- [ ] Take the ferry from Virbank City to Castelia City.
- [ ] A Pokémon Center's nurse heals and its PC works.
- [ ] A gate that had a news board shows none.
- [ ] One gym with a kept mechanism can be crossed and left.
- [ ] One cave can be walked through with nothing starting.
- [ ] Fly to a city on the other side of the region, and Surf once.
- [ ] Saving, resetting and continuing returns to the same place.
