# 04: Stage 1 is declared and the stage check reports on it

**What to build:** A stage is declared as data: its name, the zones it is made of, and its exit (the zone and warp
that leave it). Stage 1 is declared as Aspertia: the city, its eight interiors, the Pokémon Center, the gym and the
gate, with the gate's door to Route 19 as its exit. A check tool reads the stage definitions and the game's source
data and reports, by zone and reason, everything in a stage that is not a blank canvas. Run by hand on Stage 1 it
lists what is still vanilla, which is the to-do list for tickets 06 to 08 and tells them when they are done.

The check is not part of the build yet, since Stage 1 would fail it. Ticket 09 adds it.

The definition holds only what the blank canvas needs. Required trainers, the boss and the entrance belong to the
stage loop's own spec.

**Blocked by:** 01.

**Status:** ready-for-agent

- [ ] A stage definition exists as data, with a name, zones and an exit, and Stage 1 is declared with its twelve zones
      and its exit.
- [ ] The check fails, naming the zone and the reason, when a zone's header names a script file or text bank that is
      not Gauntlet's.
- [ ] The check fails when one of a zone's events names a script that is neither an entry of the zone's Gauntlet
      script file nor an allowed global script.
- [ ] The check fails when one of a zone's warps leads outside the stage and is not the stage's exit.
- [ ] The check fails when a zone is listed in two stages.
- [ ] The allowed global scripts are an explicit list, starting with what the Pokémon Center's nurse and PC need.
- [ ] The tool has tests on small made-up stages: one that passes, and one for each way of failing. They sit beside
      the tool and run as the repository's other tool tests do.
- [ ] Run by hand on Stage 1, the check lists what is still vanilla in each of its zones.
