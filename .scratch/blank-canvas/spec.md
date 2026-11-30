# Blank canvas: Stage 1, Aspertia

Status: ready-for-agent

Agreed with the user on 2026-11-30. Terms are those of `GLOSSARY.md`. The branch is decided in
`docs/adr/0001-gauntlet-on-a-long-lived-branch.md`.

## Problem Statement

Gauntlet has a design and no place to build it. The decompilation's `main` must build both ROMs byte for byte, so it
cannot carry a changed game, and the only modified builds it knows are bug fixes and shifted code. A new game still
plays the vanilla opening: a phone call, a walk home, a rival, a starter choice, a tutorial battle and a Pokémon
Center tour, all before the player may leave town. Every Gauntlet feature (required trainers, the Memory Shard, the
service NPCs, bench recovery) needs a stage to be built and tested in, and no zone is free of vanilla NPCs, triggers
and cutscenes to build it in.

## Solution

A `gauntlet` branch whose build produces a Gauntlet ROM of Black 2, and on it the first stage, Aspertia, as a blank
canvas. A new game still shows the title, Juniper's speech and the name entries, and then the player stands in
Aspertia with free control, a party of three and the Running Shoes. The town's maps and doors are all there and every
building can be entered, but nothing vanilla remains in play: no NPC, sign, trigger, item or cutscene. The Pokémon
Center's nurse and PC still work. One Gauntlet NPC stands in the gate and blocks the way to Route 19, which is the
stage's only exit. From there, Gauntlet's own NPCs, scripts and dialogue are added to clean files, one stage at a time.

## User Stories

The player:

1. As a player, I want a new game to give me control in Aspertia right after the opening fly-over, so that I am
   playing and not watching the vanilla story.
2. As a player, I want to still choose my name and appearance, so that the save is mine.
3. As a player, I want to start with a party, so that I can enter a battle as soon as one exists.
4. As a player, I want to run from the first step, so that crossing the stage is not slow.
5. As a player, I want the menu to show my Pokémon, so that I can look at my party.
6. As a player, I want every door in Aspertia to open, so that the whole stage can be explored.
7. As a player, I want to leave every building by the door I came in, so that I am never stuck inside.
8. As a player, I want the nurse to heal my party, so that the Pokémon Center does its job in a city stage.
9. As a player, I want the PC to work, so that team changes are possible where the design allows them.
10. As a player, I want the gate's exit blocked by someone who tells me it is closed, so that I understand the stage
    ends there for now.
11. As a player, I want no way around the gate on foot, so that the stage's edge is real.
12. As a player, I want no vanilla character to stop me, follow me or talk to me, so that nothing of the old story
    leaks into the stage.
13. As a player, I want no vanilla cutscene to start when I walk somewhere, so that I keep control.
14. As a player, I want to save and load inside the stage, so that a session can be continued.

The stage designer:

15. As the stage designer, I want each zone of a stage to have its own clean script file, so that I write Gauntlet's
    NPCs without reading around vanilla ones.
16. As the stage designer, I want each zone to have its own clean text bank, so that Gauntlet's dialogue is not mixed
    with vanilla lines.
17. As the stage designer, I want the vanilla scripts kept in the tree, so that I can read how the game moves a
    camera or walks an NPC when writing my own.
18. As the stage designer, I want a zone's events file to list only what Gauntlet put there, so that what stands on
    the map is exactly what I placed.
19. As the stage designer, I want one working example of a Gauntlet NPC with a script and a line of dialogue, so that
    I have a pattern to copy.
20. As the stage designer, I want the stage's zones listed in one place, so that it is clear what belongs to Stage 1.
21. As the stage designer, I want the stage's exit named in that same place, so that the later Memory Shard check has
    one door to guard.
22. As the stage designer, I want one command that builds the Gauntlet ROM and opens it at a new game, so that trying
    a change takes one step.
23. As the stage designer, I want the starting party in one obvious place and marked as a placeholder, so that I can
    change it when the real one is designed.
24. As the stage designer, I want the gym left empty, so that its trainers and boss are designed later and not
    inherited.
25. As the stage designer, I want the maps untouched, so that the stage looks like Aspertia until I choose to change
    it.
26. As the stage designer, I want the way the first stage was done written down, so that the next stage follows the
    same steps.

An agent or developer on the branch:

27. As a developer, I want a check that fails when a zone of a stage still uses a vanilla script or text bank, so that
    a missed zone is caught without playing through twelve of them.
28. As a developer, I want that check to fail when a warp leaves the stage anywhere but its exit, so that a stage
    cannot leak.
29. As a developer, I want that check to fail when an event names a script that is not Gauntlet's, so that one
    leftover NPC is caught.
30. As a developer, I want the build to stop when a new script or text file is not listed where the packers need it,
    so that a missing file is not a silent empty zone.
31. As a developer, I want `AGENTS.md` on the branch to say which rules still apply, so that I do not spend time
    matching SHA1s that cannot match.
32. As a developer, I want Gauntlet's own C code in its own files with thin hooks in the game's, so that a merge from
    `main` touches little.
33. As a developer, I want the code standards and formatter to keep applying, so that the branch's C stays readable.
34. As a developer, I want the build to compile one version only, so that a build takes half the time.

The decompilation's maintainer:

35. As the maintainer, I want `main` to keep building both ROMs byte for byte, so that the decompilation is not
    affected by the hack.
36. As the maintainer, I want naming work on `main` to reach the branch by a merge, so that Gauntlet does not fall
    behind the names.
37. As the maintainer, I want the vanilla files of a blank canvas left unchanged, so that those merges do not
    conflict.

## Implementation Decisions

The branch and its build:

- A long-lived `gauntlet` branch is cut from `main`, per the ADR. It builds Black 2 only and has no SHA1 or module
  matching checks. Commits push to `origin gauntlet`.
- The build configuration drops White 2 and the matching targets on this branch. The emulator launcher builds Black 2
  by default and starts without a vanilla save, so that it opens at a new game.
- `AGENTS.md` on the branch says that the matching rules do not apply there (both SHA1s, overlay claims, pushing to
  `main`), and that the code standards, English names and clang-format do.
- Design documents (`BRAINSTORM.md`, `GLOSSARY.md`, the ADRs, `.scratch/`) are edited only on this branch. The copies
  written on `main`'s working tree during planning move with it.

The stage definition:

- A stage is declared as data: its name, the zones it is made of, and its exit (the zone and warp that leave it).
  Stage 1 is Aspertia: the city, its eight interiors, the Pokémon Center, the gym and the gate, twelve zones, with the
  gate's door to Route 19 as the exit.
- The definition holds only what the blank canvas and its check need. Required trainers, the boss and the entrance
  are added by the stage loop's own spec.

Disconnect, not delete:

- For every zone of the stage, a new Gauntlet script file (with its map script file) and a new Gauntlet text bank are
  added, and the zone's header names them in place of the vanilla ones.
- The vanilla script files and text banks are left exactly as they are. They are reference, they keep the starter
  choice screen compiling (it reads Aspertia's text bank), and they never conflict in a merge. They are deleted later,
  once nothing uses them.
- A zone's events file is rewritten in place, since a zone has only one and it is just the list of what stands on the
  map.
- A Gauntlet script file and text bank are named after their zone with a Gauntlet prefix, so that entry labels and
  message names say at a glance whose they are. The exact prefix is the implementer's choice, used the same way for
  every stage.
- Chosen in ticket 03: `gauntlet_<zone>.s`, `init_gauntlet_<zone>.s` and `gauntlet_<zone>.txt`, whose entries and
  messages start with `Gauntlet<Zone>_`.

- One command does the disconnect for a zone: it creates and lists the Gauntlet files where they are missing, points
  the header at them and rewrites the events to keep only the warps. The gate is done by hand first, to prove the
  pattern; the other eleven zones and every later stage use the command. This was added when the tickets were agreed.

What the wipe removes and keeps:

- Removed from all twelve zones: every NPC, sign and other background event, trigger, item ball, hidden item and map
  script. That includes the mart clerks, the gate's attendant and health check, and the gym's trainers and leader.
- Kept: the maps, every warp between the twelve zones, and the Pokémon Center's nurse and PC, re-declared in the
  Gauntlet files.
- Added on 2026-11-30, in ticket 03: a zone's gimmick is not an event, so the wipe does not reach it. The gate's,
  which drew its news board and scrolled vanilla news on it, is removed. The other zones' are decided in their own
  tickets.

The exit:

- One placeholder NPC stands in the gate so that the door to Route 19 cannot be reached, and says that the way is
  closed. It is the first Gauntlet NPC, script and message. The Memory Shard's check replaces it later.
- Changed on 2026-11-30, in ticket 03: the door is three tiles wide, so the placeholder is three guards side by
  side, with one script and one message.

The opening:

- The title, Juniper's speech, the name entries, the season banner and the fly-over stay vanilla.
- The new game's first-field event stops starting the two opening scripts of Aspertia (the mother appearing, then
  Juniper's call and the warp into the house). It starts them by number within the zone's script file, so with the
  header repointed they would otherwise run whatever sits at those positions in the Gauntlet file.
- The starting state moves into the new-game setup script, which already runs before the first map load.
- The spawn point is unchanged: outdoors in Aspertia, at the zone's fly position.

The placeholder starting state, marked as a placeholder where it is written:

- Snivy, Tepig and Oshawott at level 5.
- The Running Shoes.
- The menu's Pokémon entry on, its Pokédex entry off.
- The vanilla 3,000 money, X-Transceiver and Pal Pad left as they are.

The stage check:

- A tool reads the stage definitions and the source data, and fails with the zone and the reason when, for any zone
  of a stage: its header names a script file or text bank that is not Gauntlet's; one of its events names a script
  that is neither an entry of its Gauntlet script file nor an allowed global one; or one of its warps leads outside
  the stage and is not the stage's exit.
- The build runs it, so a stage that leaks or keeps vanilla content stops the build.

## Testing Decisions

A good test here checks what the player or the designer can observe, not how the files are arranged: that a stage
with a leftover vanilla NPC is rejected, not that a particular function was called.

- **The built ROM, by hand.** Behaviour can only be seen in the emulator, which cannot be scripted here. The
  checklist, on the `gauntlet` branch:
  1. A new game reaches free control standing in Aspertia, with no cutscene after the fly-over.
  2. The party holds the three starters, the player can run, and the menu shows the Pokémon entry.
  3. Every building of the stage can be entered and left.
  4. Walking the whole of each of the twelve zones starts nothing vanilla.
  5. The nurse heals the party and the PC works.
  6. The gate's NPC blocks the door to Route 19 and says its line.
  7. Route 19 cannot be reached on foot around the gate.
  8. Saving, resetting and continuing returns to the same place.
- **The stage check, automated.** The tool is tested on small made-up stages: one that passes, and one for each way
  of failing (a vanilla script file in a header, a vanilla text bank, an event naming a vanilla script, a warp out
  that is not the exit, a zone listed in two stages). Stage 1 itself is checked by every build.
- **The build.** The packers already stop on an events file past its size limit, a script label that does not
  resolve and a message name that does not exist, and they keep doing so.
- **`main`.** After the branch is cut and the planning files are moved, `main` builds and both SHA1s match.

Prior art: the Python tests that sit beside the data and decomp tools and run them on small inputs, and the style
checker's fixture run, which keeps a clean file and a flagged file with the expected output.

## Out of Scope

- The stage loop: counting required trainers, earning the Memory Shard, locking the boss, the exit's real check.
- The whiteout's rollback and how it is done.
- EXP, Rare Candies, level caps and every other currency.
- The service NPCs, bench recovery, held items, move variants and trainer variants.
- Any trainer, including Aspertia's gym.
- Any zone outside Stage 1. Route 19 and everything beyond stay vanilla behind the blocked exit.
- Changes to maps, terrain or collision, unless the border with Route 19 turns out to be open.
- A real opening for the story, and the real starting party.
- Porting `flight` or any other experiment branch.
- White 2.

What comes after the blank canvas is set by the user when it is done.

## Further Notes

Not confirmed when the spec was written, and settled while building. Ticket 09 went through each of them; what is
still open is marked so. The steps that made Stage 1 a blank canvas, for the next stage to follow, are in
`docs/stages.md`.

- **Appending a script file and a text bank works.** Settled in ticket 03, whose comments have the details. The
  packers follow the lists of script files and script text banks, new constants at the end build, and the vanilla
  members keep their numbers and bytes. A zone's map script file stays the entry right after its script file,
  though the game loads none of them: the map scripts that run are in the zone's events. The events packer was
  changed to take a zone's scripts from the file its header names. **Still open: story 30.** A file that no list
  names is still left out without a word. No ticket of this spec built the check. `disconnect_zone.py` always lists
  the files it creates, so only a file written by hand can be missed.
- **The border with Route 19.** Settled in ticket 06: collision closes it, so no map changed. A flood fill of Aspertia
  City's terrain from the fly position reaches no tile north of z 709, and the gate's door is the only way north. The
  user confirmed in the emulator that Route 19 cannot be reached around the gate.
- **Other script calls by number.** Settled in ticket 06, which lists every C call that starts a zone's own script by
  number. None can run from inside Stage 1. **Carried forward:** the post-credits ending (`event_game_clear.c`,
  `GAME_CLEAR_STATE_SCRIPT_ENDING_B`) starts Aspertia City's script 0x20. Once a stage after the League exists, the
  Gauntlet file needs a script at that position, or the call has to move. A later stage's zones need the same search,
  which is step 6 of `docs/stages.md`.
- **The player's actor flag.** Settled in ticket 02. The flag is the hidden flag, not one that stops movement, and
  nothing in the two opening scripts cleared it. It went with the removed calls, so the player is never hidden. The
  user confirmed free control after the fly-over.
- **The nurse and the PC.** Settled in ticket 07. Both are global scripts. The nurse is an NPC of the events running
  `PokemonCenter_Global_Nurse`, put back with id 0. The PC has no event: its map tile starts `PcAccess_Global_UsePc`.
  The Medal Rally's plugin is loaded by zone number on every map load, and only scripts run its commands. The user
  kept it.
- **The hide flags.** Settled: left alone. Every zone's events are rewritten, so no flag hides anything there. The
  user found no vanilla NPC in any of the twelve zones (tickets 06 to 08).
- **Vanilla state that still exists.** Settled for Stage 1, and still open beyond it. The story's variables and flags
  are not reset or removed, and nothing in the twelve zones reads them. They matter again only if a Gauntlet script
  reuses one, or a stage runs a vanilla script that reads one. The stage check forbids a zone's vanilla scripts, so
  only the allowed global scripts (`res/gauntlet/global_scripts.json`) can bring one back, and each new one added to
  that list is worth reading for the flags it tests.

Found while building, beyond the notes above:

- **Aspertia City's gimmick (53).** Still open, and the user's to decide (ticket 06). It loads four seasonal models
  and a BG picture, hidden, and only vanilla scripts show them. So it draws nothing in the blank canvas, and Gauntlet
  could use it in a cutscene. The gate's gimmick, which drew its news board by itself, was removed (ticket 03).
- **The maps' tiles start global scripts.** Decided by the user (tickets 07 and 08): the furniture lines, the TVs'
  channel menu and the player's house's PC stay. The stage check sees events, not tiles.
- **The placeholder starters.** Known and left as is (ticket 02). They are registered in the Pokédex as seen and
  caught, and their met place may not be Aspertia City. Both go when the real starting party is designed.
