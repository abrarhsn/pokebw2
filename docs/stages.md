# Gauntlet's stages

This document is the `gauntlet` branch's own. It says how a stage is declared and made a blank canvas, the state a
stage is in before Gauntlet's own NPCs, scripts and dialogue are added to it: the maps and every door between its zones
are there, the Pokémon Center's nurse and PC work, the exit is blocked, and nothing vanilla is left in play. Stage 1,
Aspertia, was done this way (`.scratch/blank-canvas/`, whose tickets have the details), and each later stage follows
the same steps. The terms are those of `GLOSSARY.md`, and the Gauntlet files' naming is in [Scripts](scripts.md).

## What a blank canvas is

Each zone of the stage meets these. The stage check (below) tests the first three, and that the zone exists and
belongs to one stage only:

- Its header (`res/field/zones/<zone>.json`) names its own Gauntlet script file and text bank,
  `SCRIPTS_GAUNTLET_<ZONE>` and `SCRIPT_TEXT_GAUNTLET_<ZONE>`. The vanilla ones stay in the tree, unchanged, as
  reference and so that merges from `main` never conflict on them.
- Its events (`res/field/events/<zone>.json`) run only entries of its Gauntlet script file, or global scripts that
  `res/gauntlet/global_scripts.json` allows, each with what it is kept for. Those of them marked `keep` are the ones
  whose events the disconnect command keeps.
- Its warps lead to zones of the stage, except the one warp that is the stage's exit.
- Its gimmick, if it has one, has been decided (below).
- No C code starts a script of the zone by number from inside the stage (below).
- The player cannot walk out of the stage across a border, which no warp shows (below).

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

3. **Disconnect its zones** with one command, given every zone of the stage:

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
   gimmick is not an event, so it stays until it is decided with the user. One that draws or plays vanilla content
   by itself goes, by removing the zone's entry from that file: the gate's news board, gimmick 12, went that way.
   One that does nothing unless a script asks draws nothing in a blank canvas, and Gauntlet may want it later:
   Aspertia City's seasonal models, gimmick 53, are still in place, with the decision open.

4. **Check what a Pokémon Center keeps.** The command keeps the nurse, the NPC whose `script` is
   `PokemonCenter_Global_Nurse`, with `id` 0 at her vanilla tile and facing: the script moves only the actor talked
   to and the player, and the whiteout's healing scene finds her by position. She stands behind the reception counter,
   which is in the map. The PC needs no event: its map tile starts `PcAccess_Global_UsePc`. The mart clerks, the Medal
   Rally's, Wi-Fi and Mystery Gift NPCs and the tutorial go with the rest.

5. **Block the exit** until the Memory Shard's check replaces the block. Put NPCs on every tile in front of the
   exit's door, which may be several tiles wide, each running one entry of the zone's Gauntlet script file that says
   the way is closed with a message of its Gauntlet text bank. The gate's three guards are the pattern to copy:
   `gauntlet_aspertia_gate.s`, `GauntletAspertiaGate_Npc_ExitGuard`, and `gauntlet_aspertia_gate.txt`.

6. **Look for scripts started by number.** A script number from 1 to 1999 means that entry of the current zone's
   script file (`FieldScript_ResolveSCRID`), so C code that starts a zone's script by number runs whatever the
   Gauntlet file has at that position. Grep `src/` for the stage's zone constants and their numbers, and read the
   calls to `EventScriptCall_Create`, `_Start`, `_Replace` and `FieldScript_Run` that pass a zone's own number. Ticket
   06 of `.scratch/blank-canvas/` lists every such call there was on 2026-11-30, with the zone each runs in. Each one
   that can run from inside the stage must be removed, as ticket 02 removed the new game's two, or be given a Gauntlet
   entry at that position.

7. **Check the borders on foot.** The engine changes zones across a border of the map matrix
   (`res/field/matrices/`) without a warp, and the stage check sees only warps. For an outdoor zone, find its chunks
   and their neighbours in the matrix, then flood-fill the walkable tiles of the chunks' `terrain_0.csv` from where
   the player enters: no tile on the edge next to a zone outside the stage may be reached. Ticket 06 did this for
   Aspertia City. A border that is open is raised with the user before any map changes.

8. **Build and play it.** `python3 configure.py && ninja` runs the stage check and builds the ROM, and
   `./melon-run.sh` opens it at a new game. In the emulator, every building is entered and left, every zone is walked
   in full with nothing vanilla starting, the nurse heals, the PC works, the exit's NPCs block the door and say their
   line, the stage cannot be left on foot, and saving, resetting and continuing returns to the same place.

## The stage check

`tools/gauntlet/stage_check.py` reads every stage in `res/gauntlet/stages/` and lists, by stage, zone and reason, what
keeps each from being a blank canvas: a zone that does not exist or is in two stages, a header naming another script
file or text bank than the zone's Gauntlet ones, an event running a script that is neither an entry of the zone's
`gauntlet_<zone>.s` nor an allowed global script, a warp out of the stage that is not its exit, an exit that does not
lead out, and an allowed global script that is no entry of a `global_*.s` file. It exits with 1 when it lists
anything.

The build runs it as `stage_check.py --stamp build/stages.ok`, which prints nothing and writes the stamp when every
stage passes, and the ROM depends on the stamp (`configure.py`). So a stage that leaks or keeps vanilla content stops
the build with the check's list, and the ROM is not built. Its tests, on small made-up stages, are
`.venv/bin/python -m unittest tools.gauntlet.test_stage_check`.
