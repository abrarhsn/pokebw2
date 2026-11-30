# 04: Every zone is a blank canvas, and the build checks it

**What to build:** The whole game is empty of vanilla content. The other 603 zones are disconnected in one run of the
command, so every zone of the game has its own Gauntlet script file and text bank, events that hold only its warps
and what the spec keeps, and no wild encounters. Aspertia's twelve zones lose their encounter tables too, where they
have one. The three guards leave the gate's events, so the player walks on to Route 19; their script and message stay
in the gate's Gauntlet files as the pattern for an exit's block.

The stage check gains rules that hold for every zone of the game, in a stage or not: the header names the zone's
Gauntlet script file and text bank, every event runs a script of that file or an allowed global script, and the
header names no encounter table. The rules about warps and the exit stay for declared stages only, and Aspertia stays
the one declared stage. The build already runs the check, so from this ticket on any zone that regains vanilla
content stops the build.

After this ticket the mainland can be reached only by Fly (ticket 02), until the travel tickets bring the ferry
back.

**Blocked by:** 03.

**Status:** ready-for-agent

- [ ] Every one of the 615 zones' headers names its own Gauntlet script file and text bank, and no encounter table.
- [ ] Every zone's events hold its warps and nothing else but kept events: the 20 nurses with id 0 at their tiles,
      the 65 Strength boulders with their vanilla ids, the elevators' background events and the Hidden Grottoes'
      entrances.
- [ ] No vanilla script file, text bank or encounter table changed.
- [ ] The gate's events hold no guard, and its Gauntlet script and message for the exit's block are still there.
- [ ] The stage check lists a zone outside any stage that names a vanilla script file, a vanilla text bank, an event
      running a vanilla script or an encounter table, and its tests cover each on a made-up tree.
- [ ] The stage check passes on the real tree, in the build.
- [ ] The state on a new save of the two flags that hide four of Victory Road's boulders is found and written in
      this ticket's comments, and the boulders are visible.
- [ ] The built events archive, dumped back, shows no NPC but nurses and boulders, no background event but
      elevators and grotto entrances, and no trigger or map script, in any zone.
- [ ] The stage document says what is now done for every zone, and that blocking a stage's exit belongs to the stage
      loop and not to making a blank canvas.
- [ ] The branch builds with no compiler warnings.

**For the user to confirm in the emulator**, from a new game:

- [ ] The gate is open, and Route 19's grass starts no battle.
- [ ] A city reached by Fly has nobody in it, and nothing starts when walking through it.
- [ ] That city's nurse heals and its PC works.
- [ ] A building elevator takes the player to another floor.
- [ ] A Strength boulder can be pushed.
