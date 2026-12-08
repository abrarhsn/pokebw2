# Gauntlet's stages

This document is the `gauntlet` branch's own. It says how a stage is declared and made a blank canvas, the state a
stage is in before Gauntlet's own NPCs, scripts and dialogue are added to it: the maps and every door between its zones
are there, the Pokémon Center's nurse and PC work, and nothing vanilla is left in play. Stage 1, Aspertia, was done this
way (`.scratch/blank-canvas/`, whose tickets have the details). Then every zone of the game was made a blank canvas at
once, with every way of travelling kept (`.scratch/blank-canvas-every-zone/`, 2026-11-30 to 2026-12-01), so a later
stage starts from zones that are already clean and follows only the steps that are a stage's own. The terms are those
of `GLOSSARY.md`, and the Gauntlet files' naming is in [Scripts](scripts.md).

## What is already done for every zone

All 615 zones are blank canvases, and the build keeps them so. Every zone has its own Gauntlet script file, map script
file and text bank, which its header names, and no encounter table. Read back from the built events archive on
2026-12-01 (`events_census.py`, below), the game's events are:

- 117 NPCs: the 20 nurses (the 18 Pokémon Centers, the League's and Victory Road's), the 65 Strength boulders, the 23
  NPCs that run a way of travelling (the ferry's, planes', boats', train's and Unity Tower's attendants and Clay
  Tunnel's ten mine cart workers) and the 9 invisible objects that Icirrus's gym switches move.
- 97 background events: the building elevators' 56 panel tiles, the Hidden Grottoes' 33 entrances, and 8 travel
  switches of Driftveil's gym and the League.
- 88 triggers and 27 map scripts, every one a Gauntlet script of travel or of a kept mechanism. The player's house has
  had a 28th since, the map script condition that starts the Recruitment scene.
- The 1,089 warps, as vanilla had them.

A new game starts in the player's bedroom, in their house in Aspertia City (`ZONE_ASPERTIA_CITY_2`, at the tile
`LoadAspertiaCitySpawnInfo` gives in `system/zone/zone_spawn.c`), where the house starts the Recruitment scene, which
leads to the Briefing scene in Striaton City's old lab, which gives the player control back in the bedroom once it is
over ([Scripts](scripts.md)); a ROM built with `configure.py --skip-recruitment-scene` starts there past both scenes,
with control. It gives a placeholder party that knows Fly, Surf, Waterfall, Strength and Dive, and unlocks all 24 Fly
destinations (`global_new_game.s`, marked as a placeholder). Nothing blocks the way between places: from the house every
zone of the game can be reached but the 139 on the out-of-reach list (below).

A new game first asks "Enter debug mode?". Yes starts a Debug mode game on the Debug island instead
([Scripts](scripts.md)): `ZONE_DEBUG_ISLAND`, which was `ZONE_BLACK_CITY_4`, one of the unused placeholder zones,
renamed with `rename_constant.py` so that its Gauntlet script file, map script file, text bank and events file are named
after the island (`gauntlet_debug_island.s`, `init_gauntlet_debug_island.s`,
`res/text/script/gauntlet_debug_island.txt`, `res/field/events/debug_island.json`), so the game keeps its 615 zones. Its
header (`res/field/zones/debug_island.json`) names one of the ROM's unused flat grounds, `MAP_MATRIX_M_BBUILL03`: one
map of 32 by 32 tiles with no props, whose plane is only its middle 16 by 16 tiles, at the user's request on 2026-12-02
(the model's positions and UVs halved, and every tile outside 8 to 23 on either axis given the collision flag), drawn with
`AREA_0`, an outdoor area that no zone used, whose
texture set is the plane's own, lit by the time of day. It has no camera bounds (65535), lets the player fly from it,
plays Route 1's music and names the place "Debug Island", a place of Gauntlet's added at the end of
`generated/places.txt` with its name in `res/field/places/debug_island.json`, which needed no code. Pointing it at the
unused 96 by 96 ground, `MAP_MATRIX_WHITE0301`, is one line of the header. The player starts near its middle, at the
tile and facing of `constants/gauntlet_debug_mode.h`, with the debug party in place of the placeholder party: six level
50 Pokémon on Debug mode's sets, Flygon knowing Fly ([Scripts](scripts.md)). Its only events are seven NPCs. The six
Sparring Pokémon stand still in a row three tiles ahead of the start (row 17, every other tile from 11 to 21), facing
the player, with no hide flag: Arcanine, Nidoking, Milotic, Flygon, Snorlax and Sableye, each with its species' field
sprite and running its own entry of `gauntlet_debug_island.s`, a trainer battle against the Sparring trainer slot
([Scripts](scripts.md)). The seventh is the Move Maestro's prototype, with Alder's field sprite as a stand-in, standing
still two tiles to the left of the start, at (14, 20), facing it, with no hide flag; his entry opens his menu on the
bottom screen and changes nothing ([Scripts](scripts.md)). It has no warps, signs, triggers or map scripts. The island is a blank canvas like every zone
and belongs to no stage. Only Gauntlet's C reaches it, which the reachability check cannot see, so it is on the
out-of-reach list in a group of its own; flying is its one way out, and nothing leads back to it.
`tools/gauntlet/test_debug_mode.py` checks its header, its ground, its events and its place on the list, and
`tools/gauntlet/test_sparring_pokemon.py` its Sparring Pokémon and `tools/gauntlet/test_move_maestro.py` its Move
Maestro. A ROM built for players, with `configure.py --no-debug-mode`, asks no question and goes from the intro's
fade-in to the gender selector, so nothing leads to the island; its zone and files, the Move Maestro among them, stay
in the ROM, out of reach, and both checks below see them as on any build
([Scripts](scripts.md)).

## How travel is kept

Travel is every way the vanilla game moves the player, between places and through a place.
`.scratch/blank-canvas-every-zone/travel-inventory.md` lists every vanilla script that moves the player, with what
runs it and what it tested, and the tickets beside it say how each was kept. In short:

- **A trip between two zones** is two Gauntlet scripts: the departure, in the zone's own file, which asks one neutral
  yes or no question where an NPC is asked, plays vanilla's boarding animation, reserves the arrival and changes the
  map; and the arrival, in the destination's file, which fades back in. No trip tests a story flag, a price, an item or
  the time of day. [Scripts](scripts.md) has the pattern, with the ferry as its example.
- **A kept mechanism inside a place** (a gym's rides, switches and statues, the League's pads, the ruins' stairs and
  door) runs Gauntlet scripts from vanilla's events, at vanilla's tiles. Where the engine starts a zone's script by
  number, the Gauntlet file has a script at that number, and the stage check's `STARTED_BY_NUMBER` holds it there.
  Where a mechanism needs state set when the zone loads, a Gauntlet map script does only that. No mechanism starts a
  battle.
- **Global scripts that are travel** stay global and their events stay as vanilla had them: the building elevators,
  the Hidden Grottoes' entrances and the Strength boulders, each on `res/gauntlet/global_scripts.json` with what it is
  kept for.
- **Rooms that vanilla picked for the player** come in a fixed order, each doorway remembering its next room in a saved
  work of Gauntlet's own (`EVENT_WORK_GAUNTLET_*` in `generated/vars.txt`).
- **Thin hooks in the game's C**, each marked `// Gauntlet:`, where the data alone could not keep a way open: a script
  that a file does not have runs nothing (`src/gauntlet/gauntlet_script.c`); Caitlin's room skips her missing actor;
  Unity Tower's floor select opens every floor; Opelucid's gym tiers need only their buttons; the Abyssal Ruins' step
  limit and the Flash and Strength offers at their old walls are off (`src/gauntlet/gauntlet_abyssal_ruins.c`); the
  field shows night while the Recruitment scene or the Briefing scene is to be played
  (`src/gauntlet/gauntlet_night.c`); and `SetBGEntityLocation`'s off-by-one is fixed in every build, since Join
  Avenue has no background events.

The Abyssal Ruins' two engine rules were switched off by the user on 2026-12-01 (ticket 15 of the blank canvas for
every zone). Neither runs from an event, so emptying the ruins' zones had left both running vanilla's global scripts and
text: the step limit's warnings at the 0th, 100th, 300th and 450th step and the torrent from the 500th, which washes the
player out to Undella Bay, and the Flash and Strength offers at two walls that were NPCs and are gone, so their scripts
would only shake the camera and say that a wall moved. The step count is still kept in the save, for a stage that wants
a limit of its own.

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

4. **Check what a Pokémon Center keeps.** This too is done for every zone. The command keeps the nurse, the NPC whose
   `script` is `PokemonCenter_Global_Nurse`, with `id` 0 at her vanilla tile and facing: the script moves only the actor
   talked to and the player, and the whiteout's healing scene finds her by position. She stands behind the reception
   counter, which is in the map. The PC needs no event: its map tile starts `PcAccess_Global_UsePc`. The mart clerks,
   the Medal Rally's, Wi-Fi and Mystery Gift NPCs and the tutorial go with the rest.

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

7. **Build and play it.** `python3 configure.py && ninja` runs the two checks and builds the ROM, and
   `./melon-run.sh` opens it at a new game. In the emulator, every building is entered and left, every zone is walked
   in full with nothing vanilla starting, the nurse heals, the PC works, the stage cannot be left on foot but by its
   exit, and saving, resetting and continuing returns to the same place.

## The two checks

Two checks run in every build, before the ROM is built, and each stops the build with its list when it fails:

- **The stage check** tests that every zone is a blank canvas: what its header names, what its events run, its
  gimmick, and that every trip's reserved arrival and every number the engine starts exists. For a declared stage it
  also tests that the stage is closed but for its exit. So a zone that regains vanilla content, from a merge from
  `main` or a mistake, stops the build.
- **The reachability check** tests that every zone can be reached from where a new game starts, or is on the
  out-of-reach list with its reason. So a place that drops out of reach, by a warp or a trip removed, stops the build.

Neither sees what only the emulator shows: that a script does what it should on screen, or that a mechanism inside one
zone can be crossed tile by tile.

### The stage check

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

### The reachability check

`tools/gauntlet/reachability_check.py` answers "which zones can the player not reach?" from the source data. It builds
the graph of zones from the warps, the borders of the matrices' grids of zones (`res/field/matrices/`), the map
changes in the zones' Gauntlet script files, the kept global scripts that change the map (the building elevators,
whose floor tables list the zones whose panels share a set, and the Hidden Grottoes' entrances), Dive from Undella
Bay, and Fly to each town map place whose arrival flag the new game sets. It starts where a new game starts, in the
player's house in Aspertia City, and prints by place every zone it cannot reach that is not on the out-of-reach list,
then every zone on the list that it can reach, then every map change of a Gauntlet script whose destination it cannot
read, and exits with 1 when it prints any:

    .venv/bin/python tools/gauntlet/reachability_check.py
    .venv/bin/python tools/gauntlet/reachability_check.py --why ZONE_A ZONE_B    # the way to each, or why not
    .venv/bin/python tools/gauntlet/reachability_check.py --from ZONE_A --no-fly --why ZONE_B

Fly reaches every city from the first step, so a way of travelling between places changes nothing in the report;
`--from` and `--no-fly` check it on its own, both ways. A Gauntlet script's map change is read when its command is a
`MapChange` command to a `ZONE_` constant, or one whose destination the engine fixes (`CallLeagueLiftWarp`,
`HiddenHollowCallWarpIn` and `HiddenHollowCallWarpOut`, `CallDiving`); any other (`ElevatorChangeMap`, a variable for
the zone) is listed, since the check cannot follow it.

`res/gauntlet/out_of_reach.json` (`out_of_reach.schema.json`) is the list of the zones meant to stay out of reach, in
groups that share a reason: the activity rooms, the flashback and cutscene rooms, White 2's town and White 2's room of
the Plasma Frigate's pads, the unused zones left over from Black and White, Route 10 and the Day Care, 139 zones in 16
groups on 2026-12-01; since 2026-12-02 the Debug island, which was one of the unused zones, has a 17th group of its own.
A zone that becomes a place of Gauntlet's leaves the list.

The build runs it as `reachability_check.py --stamp build/reachability.ok`, beside the stage check, which prints nothing
and writes the stamp when every zone is reached or listed, and the ROM depends on that stamp too (`configure.py`). So a
zone that drops out of reach, a listed zone that becomes reachable, a map change the check cannot read and a mistake in
the list each stop the build with the check's report.

The check works on zones, not tiles, so it can overstate what is reachable: a warp or a border counts wherever its tile
is, and a script's map change counts whether or not an event runs it. Two zones that the data alone would lead to cannot
be entered in the game, and the check follows the game: Route 10, which borders Opelucid City in the overworld's grid
but whose three cells are the filler map of trees, every tile a wall, so the check crosses no border with a cell of a
filler map (`FILLER_MAPS`); and the Day Care (`ZONE_ROUTE_3_3`), whose one warp Gauntlet's C skips (`IsWarpIntoDayCare`,
`field/event/event_data_system.c`), since Gauntlet has no EXP, and so does the check. Both are on the out-of-reach list.
It understates in one place: a warp to zone 65535, which leads back to wherever the player came in, is not followed, so
with `--no-fly` the League's plaza shows no way back out, though its door has one. The tile-level flood fill (step 6
above) stays the tool for a stage's own border check. Its tests, on small made-up trees, are `.venv/bin/python -m
unittest tools.gauntlet.test_reachability_check`.
