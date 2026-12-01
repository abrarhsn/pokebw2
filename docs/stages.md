# Gauntlet's stages

This document is the `gauntlet` branch's own. It says how a stage is declared and made a blank canvas, the state a
stage is in before Gauntlet's own NPCs, scripts and dialogue are added to it: the maps and every door between its zones
are there, the Pokémon Center's nurse and PC work, and nothing vanilla is left in play. Stage 1, Aspertia, was done this
way (`.scratch/blank-canvas/`, whose tickets have the details). Then every zone of the game was made a blank canvas at
once (`.scratch/blank-canvas-every-zone/`, 2026-11-30), so a later stage starts from zones that are already clean and
follows only the steps that are a stage's own. The terms are those of `GLOSSARY.md`, and the Gauntlet files' naming is
in [Scripts](scripts.md).

## What a blank canvas is

Every zone of the game, in a stage or not, meets these, and the stage check (below) tests them on every build:

- Its header (`res/field/zones/<zone>.json`) names its own Gauntlet script file and text bank,
  `SCRIPTS_GAUNTLET_<ZONE>` and `SCRIPT_TEXT_GAUNTLET_<ZONE>`, and no encounter table (`encounters` is `null`). The
  vanilla files and the encounter tables stay in the tree, unchanged, as reference and so that merges from `main` never
  conflict on them.
- Its events (`res/field/events/<zone>.json`) run only entries of its Gauntlet script file, or global scripts that
  `res/gauntlet/global_scripts.json` allows, each with what it is kept for. Those of them marked `keep` are the ones
  whose events the disconnect command keeps: the 20 nurses, the 65 Strength boulders, the building elevators' panels and
  the Hidden Grottoes' entrances.
- It has no gimmick that shows vanilla content by itself (`res/field/zone_gimmicks/zone_gimmicks.json`): the gate's
  news board, gimmick 12, or Join Avenue's two, gimmicks 33 and 34, which spawn its shops' NPCs and visitors. The stage
  check lists these three in `VANILLA_GIMMICKS`.

Each zone of a declared stage also meets these. The stage check tests the first, and that the zone exists and belongs
to one stage only:

- Its warps lead to zones of the stage, except the one warp that is the stage's exit.
- Its gimmick, if it has one, is one that Gauntlet wants there (below).
- No C code starts a script of the zone by number from inside the stage (below).
- The player cannot walk out of the stage across a border, which no warp shows (below).

Nothing physical marks a stage's edge in a blank canvas. Blocking a stage's exit until it is cleared belongs to the
stage loop, with the Memory Shard's check, and not to making a blank canvas: the three guards that blocked Stage 1's
exit left the gate's events when every zone was made a blank canvas, and their script and message stay in the gate's
Gauntlet files (`gauntlet_aspertia_gate.s`, `GauntletAspertiaGate_Npc_ExitGuard`, and `gauntlet_aspertia_gate.txt`) as
the pattern for the exit's block.

What a blank canvas keeps on purpose: the maps, unchanged, with the scripts their tiles start (furniture lines, TVs, a
house's PC), which the user chose to keep on 2026-11-30; the Pokémon Centers' Medal Rally plugin, which only scripts
use; and the story's flags and variables, which nothing in a blank canvas reads.

## The steps

1. **Declare the stage** in `res/gauntlet/stages/<stage>.json`, named after the stage, not its number
   (`stage.schema.json`): its `name`, its `zones` by their constants (`generated/zones.txt`), and its `exit`, the
   `zone` and the index in that zone's `warps` of the one warp that leaves the stage. To find the zones, start from the
   outdoor zone and follow every warp of its events, and of the zones they lead to, until each leads back to a zone
   already listed or out through the exit. A zone belongs to one stage only. Stage 1's is `aspertia.json`.

2. **Run the stage check by hand** for the list of what is still vanilla, zone by zone:

       .venv/bin/python tools/gauntlet/stage_check.py

   The build runs it too, and stops with the whole list when any stage fails. So a stage's declaration and its
   disconnected zones go in the same commit, or the declaration last.

3. **Disconnect its zones.** This is done for every zone of the game, which `disconnect_zone.py --all` disconnected
   on 2026-11-30, so a new stage skips it; it is for a zone that comes back vanilla, as from a merge from `main`, which
   the stage check lists. The command, given the zones:

       .venv/bin/python tools/gauntlet/disconnect_zone.py ZONE_A ZONE_B ...

   For each zone it creates `gauntlet_<zone>.s`, `init_gauntlet_<zone>.s` and `gauntlet_<zone>.txt` where they are
   missing, lists them at the end of `generated/field_scripts.txt` and `generated/script_text_banks.txt` with the map
   script file right after the script file, points the header at them, sets the header's `encounters` to `null`
   (the encounter table's file stays), and empties the events but for the warps and the NPCs and background events
   that run a global script `res/gauntlet/global_scripts.json` marks with `keep`: the nurse, given id 0 at her own
   tile, and the Strength boulders, building elevators and Hidden Grotto entrances, exactly as vanilla has them. It
   leaves a zone that is already disconnected alone, so it is safe to run again. `--all` in place of the zones runs it
   on every zone of the game. [Scripts](scripts.md) has the rest.

   The command prints a line for each zone that has a gimmick (`res/field/zone_gimmicks/zone_gimmicks.json`). A
   gimmick is not an event, so emptying the events leaves it running. One that draws or plays vanilla content by
   itself goes, by removing the zone's entry from that file, one line each to put back: the gates' news boards,
   gimmick 12, and Join Avenue's two, gimmicks 33 and 34, went that way on 2026-12-01, and the stage check stops the
   build if one comes back. Every other gimmick stays, since it does nothing unless a script asks or is part of the
   map, and Gauntlet may want it later. Aspertia City's seasonal models, gimmick 53, stay: the user settled that on
   2026-11-30.

4. **Check what a Pokémon Center keeps.** This too is done for every zone. The command keeps the nurse, the NPC whose `script` is
   `PokemonCenter_Global_Nurse`, with `id` 0 at her vanilla tile and facing: the script moves only the actor talked
   to and the player, and the whiteout's healing scene finds her by position. She stands behind the reception counter,
   which is in the map. The PC needs no event: its map tile starts `PcAccess_Global_UsePc`. The mart clerks, the Medal
   Rally's, Wi-Fi and Mystery Gift NPCs and the tutorial go with the rest.

5. **Look for scripts started by number.** A script number from 1 to 1999 means that entry of the current zone's
   script file (`FieldScript_ResolveSCRID`), so C code that starts a zone's script by number runs whatever the
   Gauntlet file has at that position. Grep `src/` for the stage's zone constants and their numbers, and read the
   calls to `EventScriptCall_Create`, `_Start`, `_Replace` and `FieldScript_Run` that pass a zone's own number. Ticket
   06 of `.scratch/blank-canvas/` lists every such call there was on 2026-11-30, with the zone each runs in. Each one
   that can run from inside the stage must be removed, as ticket 02 removed the new game's two, or be given a Gauntlet
   entry at that position. A kept gimmick's numbers go in the stage check's `STARTED_BY_NUMBER`, which then holds the
   zone's Gauntlet script file to them, as it does for Castelia's gym rides and Nimbasa's roller coaster: their files
   pad with entries where needed, and a comment at the top of each says which numbers are fixed.

6. **Check the borders on foot.** The engine changes zones across a border of the map matrix
   (`res/field/matrices/`) without a warp, and the stage check sees only warps. For an outdoor zone, find its chunks
   and their neighbours in the matrix, then flood-fill the walkable tiles of the chunks' `terrain_0.csv` from where
   the player enters: no tile on the edge next to a zone outside the stage may be reached. Ticket 06 did this for
   Aspertia City. A border that is open is raised with the user before any map changes.

7. **Build and play it.** `python3 configure.py && ninja` runs the stage check and builds the ROM, and
   `./melon-run.sh` opens it at a new game. In the emulator, every building is entered and left, every zone is walked
   in full with nothing vanilla starting, the nurse heals, the PC works, the stage cannot be left on foot but by its
   exit, and saving, resetting and continuing returns to the same place.

## The stage check

`tools/gauntlet/stage_check.py` reads every zone header in `res/field/zones/` and every stage in
`res/gauntlet/stages/`, and lists, by stage, zone and reason, what keeps a zone from being a blank canvas or a stage
from being closed but for its exit. For every zone of the game: a header naming another script file or text bank than
the zone's Gauntlet ones, a header naming an encounter table, an event running a script that is neither an entry
of the zone's `gauntlet_<zone>.s` nor an allowed global script, and a departure of `gauntlet_<zone>.s` whose reserved
arrival is no entry of the Gauntlet script file of the zone its map change leads to ([Scripts](scripts.md) has the
pattern for a trip), and a zone whose gimmick starts its scripts by number, listed with those numbers in the check's
`STARTED_BY_NUMBER` (Castelia's gym, its second zone and Nimbasa's roller coaster), whose Gauntlet script file has no
entry at one of them. For a stage's zones: a zone that does not exist or is
in two stages, a warp out of the stage that is not its exit, and an exit that does not lead out. And an allowed global
script that is no entry of a `global_*.s` file. A stage's zones come first, under the stage's name, then every other
zone under "Outside any stage". It exits with 1 when it lists anything.

The build runs it as `stage_check.py --stamp build/stages.ok`, which prints nothing and writes the stamp when every
zone and stage passes, and the ROM depends on the stamp (`configure.py`). So any zone that regains vanilla content, and
a stage that leaks, stops the build with the check's list, and the ROM is not built. Its tests, on small made-up trees,
are `.venv/bin/python -m unittest tools.gauntlet.test_stage_check`.

`tools/gauntlet/events_census.py` checks the built data rather than the source: it reads the events archive that the
build packed (`build/b2_us/files/a/1/2/6`, with the zone headers of `a/0/1/2`) and counts, over every zone, the NPCs,
background events, triggers and map scripts by the script each runs, and the warps; `--zones` lists each zone's events
but its warps. Its tests are `.venv/bin/python -m unittest tools.gauntlet.test_events_census`.

## The reachability check

`tools/gauntlet/reachability_check.py` answers "which zones can the player not reach?" from the source data. It builds
the graph of zones from the warps, the borders of the matrices' grids of zones (`res/field/matrices/`), the map
changes in the zones' Gauntlet script files, the kept global scripts that change the map (the building elevators,
whose floor tables list the zones whose panels share a set, and the Hidden Grottoes' entrances), Dive from Undella
Bay, and Fly to each town map place whose arrival flag the new game sets. It starts where a new game starts, in
Aspertia City, and prints by place every zone it cannot reach that is not on the out-of-reach list, then every zone on
the list that it can reach, then every map change of a Gauntlet script whose destination it cannot read, and exits
with 1 when it prints any:

    .venv/bin/python tools/gauntlet/reachability_check.py
    .venv/bin/python tools/gauntlet/reachability_check.py --why ZONE_A ZONE_B    # the way to each, or why not
    .venv/bin/python tools/gauntlet/reachability_check.py --from ZONE_A --no-fly --why ZONE_B

Fly reaches every city from the first step, so a way of travelling between places changes nothing in the report;
`--from` and `--no-fly` check it on its own, both ways. A Gauntlet script's map change is read when its command is a
`MapChange` command to a `ZONE_` constant, or one whose destination the engine fixes (`CallLeagueLiftWarp`,
`HiddenHollowCallWarpIn` and `HiddenHollowCallWarpOut`, `CallDiving`); any other (`ElevatorChangeMap`, a variable for
the zone) is listed, since the check cannot follow it.

`res/gauntlet/out_of_reach.json` (`out_of_reach.schema.json`) is the list of the zones meant to stay out of reach, in
groups that share a reason: the activity rooms, the flashback and cutscene rooms, and the unused zones left over from
Black and White. A zone that becomes a place of Gauntlet's leaves the list.

The check works on zones, not tiles, so it can overstate what is reachable: a warp or a border counts wherever its tile
is, and a script's map change counts whether or not an event runs it. The tile-level flood fill (step 6 above) stays
the tool for a stage's own border check. Its tests, on small made-up trees, are `.venv/bin/python -m unittest
tools.gauntlet.test_reachability_check`.
