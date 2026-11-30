# 03: The gate is a blank canvas and its exit is blocked

**What to build:** The first disconnect, done by hand on the smallest zone of Stage 1, the gate. The gate gets its own
Gauntlet script file, map script file and text bank, its header names them in place of the vanilla ones, and its
events are rewritten to hold only its warps and one new NPC. That NPC stands so that the door to Route 19 cannot be
reached, and says that the way is closed. It is the first Gauntlet NPC, script and message, and the pattern later
stages copy. Nothing vanilla is left in the gate: no attendant, health check or news board. The vanilla script file
and text bank of the gate are not edited.

This ticket carries the spec's main risk: appending a script file and a text bank to the game's lists has never been
tried. A zone's map script file must stay the entry right after its script file.

It also reserves the Gauntlet files of the other eleven zones of Stage 1 (the city, its eight interiors, the Pokémon
Center and the gym): empty script files, map script files and text banks, listed and built, with those zones' headers
left pointing at the vanilla files. Tickets 06 to 08 then fill them without each appending to the same lists.

**Blocked by:** 02 (the gate cannot be reached in play until the opening is cut).

**Status:** ready-for-agent

- [ ] The gate has a Gauntlet script file, map script file and text bank, listed where the packers need them, and the
      branch builds with them.
- [ ] The gate's header names the Gauntlet script file and text bank.
- [ ] The gate's vanilla script file and text bank are unchanged.
- [ ] The gate's events hold only its warps and the one Gauntlet NPC.
- [ ] The NPC has a script that shows one message from the Gauntlet text bank saying the way is closed.
- [ ] Empty Gauntlet script files, map script files and text banks exist for the other eleven zones of Stage 1, listed
      and built, and those zones' headers are unchanged.
- [ ] The naming of Gauntlet script files, entries, text banks and messages is chosen and used the same way for all
      twelve zones.
- [ ] What was learned about appending to the lists is added to this ticket's comments, and the spec's note about it
      is updated.

**For the user to confirm in the emulator:**

- [ ] Walking into the gate starts nothing: no health check, no attendant, no news board.
- [ ] The NPC blocks the door to Route 19, and no path leads past it.
- [ ] Talking to the NPC shows its line.
- [ ] The door back to Aspertia City works.

If the vanilla town's own triggers keep the player from reaching the gate, these wait until ticket 06 is done.
