# 15: The Abyssal Ruins can be entered, climbed and left

**What to build:** The player can dive into the Abyssal Ruins from Undella Bay, climb to every floor and come back
to the surface.

- **The way in** needs no event: the engine starts the global Dive prompt from the water above the ruins, and the
  placeholder party knows Dive (ticket 02). It is checked here that nothing else is needed.
- **The way out.** Each of the four entrances has a trigger that dives the player back out to Undella Bay.
- **The stairs.** Eight triggers climb between the four floors, each asking first, each with an arrival script on
  the other side. Gauntlet's ask in Gauntlet's words.
- **The wall puzzles.** Two floors each have two wall-puzzle triggers, which the inventory infers open the way to
  the next stairs and did not trace. They are traced here. If the stairs cannot be reached without them, Gauntlet
  keeps what moves the wall.
- **The step limit.** The engine counts the player's steps in the ruins and, at the limit, starts a global script
  that washes the player out. It starts by itself and is vanilla's rule, not a way of travelling. What it does with
  every zone script gone is found here, and whether it stays is raised with the user.

`travel-inventory.md` has the vanilla scripts, the events and the targets.

**Blocked by:** 02, 07.

**Status:** resolved

- [x] Diving above the ruins in Undella Bay takes the player inside, on a new save.
- [x] Each of the four entrances' triggers dives the player back out to Undella Bay.
- [x] Each of the eight stairs takes the player to its floor and back, in control on arrival.
- [x] Every floor can be reached, and how the wall puzzles work and what was kept of them is written in this
      ticket's comments.
- [x] What the step limit does now is written in this ticket's comments, and the user has decided whether it stays.
- [x] Every script and message of the ruins' zones is Gauntlet's, and the stage check passes.
- [x] The reachability tool no longer lists any of the ruins' zones.
- [x] The branch builds.

**For the user to confirm in the emulator:**

- [x] Dive into the ruins, climb one flight of stairs and come back to the surface.

## Comments

### 2026-12-01, the implementer of ticket 15

**The zones.** `ZONE_ABYSSAL_RUINS` to `_4` are the four entrances, on the sea floor under Undella Bay's four dive
spots (`UNDELLA_BAY_DIVE_WARPS`, `weather_billboard_color.c`). Each has a warp into the ruins' lowest floor,
`ZONE_ABYSSAL_RUINS_5`. `_6`, `_7` and `_8` are the floors above it, and `IsZoneAbyssalRuinsInside` counts `_5` to `_8`
as inside.

**The way in needs nothing more.** The engine starts `FieldMove_Global_DivePrompt` (0x271b) when A is pressed on one of
the four spots (`map_event.c`). The prompt tests only that a party Pokémon knows Dive (the placeholder party does,
ticket 02) and that no partner follows (flag 0x966, clear on a new save). Then it dives into the entrance under that
spot. The reachability check follows the same rule (`Dive`).

**What was built.**

- `gauntlet_abyssal_ruins.s`, `_2.s`, `_3.s`, `_4.s`: `GauntletAbyssalRuins<N>_Trigger_DiveOut` (entry 1), at vanilla's
  trigger at the end of each entrance's rail. As vanilla's did, it swims the player four tiles down the rail, sets the
  spot in Undella Bay above that entrance as where to surface (`FieldSetNextZone ZONE_UNDELLA_BAY, 1, x, 5, z`, with
  vanilla's x and z), and surfaces with `CallDiving 1`. A dive out is one engine event that ends in the bay, so it
  reserves no arrival script. It asks nothing, as vanilla's trigger didn't.
- `gauntlet_abyssal_ruins_5.s` to `_8.s`: the eight stairs, at vanilla's trigger tiles and sizes. Each asks "Stairs lead
  up from here. Climb to the floor above?" or "Stairs lead down from here. Climb to the floor below?" from its own
  zone's bank, with `SystemMessage` as vanilla's did. On Yes, the player takes vanilla's steps onto the stairs from
  whichever tile of the trigger they are on, rises or sinks (`PlayerMoveToYAsync`), fades out and arrives on the other
  floor at vanilla's tile and facing. On No, the player steps back off the trigger. Each floor has one arrival for each
  floor it is reached from (`_Event_ArriveFromBelow`, `_Event_ArriveFromAbove`), which plays the stairs' sound, walks
  the player off the stairs and fades in, as vanilla's did. The entries:
  - `_5`: up (entry 1), arrival from `_6` (2).
  - `_6`: north up, south up, down (1 to 3), arrivals from `_5` and `_7` (4, 5).
  - `_7`: up, north down, south down (1 to 3), arrivals from `_6` and `_8` (4, 5).
  - `_8`: down (1), arrival from `_7` (2).

**Dropped.** From the floors: the 37 sign triggers (the ruins' writing), the 6 wall-puzzle triggers, the 6 wall NPCs
and the 46 item balls, along with the medal (`MedalGive 100`) that vanilla gave on the climb from `_7` to `_8`. The
map scripts: `_5` to `_8`'s `EVENT_WORK_ABYSSAL_RUINS_PROGRESS_STATE` setups and wall placement, and the entrances'
`StartUnderwaterEffect`, which draws the underwater shimmer, and their town map flag. The underwater effect is one of
the questions raised with the user.

**The wall puzzles, traced.** The inventory's guess was wrong in the count and in what opens the walls (corrected in
`travel-inventory.md`). `_5`, `_6` and `_7` each have a wall in front of their stairs up, and each wall is two NPCs, 0
and 1 (`OBJ_CODE_185`, the wall, and `OBJ_CODE_MODEL_CUBE`, both `System_Global_Passerby`):

- `_5`: the sign at (80, 79), read with A, moves the wall while the step count is 190 or less
  (`AbyssalRuins5_Trigger_WallPuzzleSign`, `GetStepCounter`).
- `_6`: the wall moves when Flash is used from (14, 26) or (14, 27) (`ABYSSAL_RUINS_FLASH_ROCK_RADIUS`,
  `event_hm_event.c`), which runs the global `AbyssalRuins_Global_WallMovedA` (#7, 0x28ec). Its two wall-puzzle
  triggers are only signs.
- `_7`: the same, with Strength from (40, 26) or (40, 27) and `AbyssalRuins_Global_WallMovedB` (#8, 0x28ed).

The walls were NPCs, and ticket 04's disconnect removed every NPC of these zones, so the walls are gone. A flood fill
over each floor's collision (tile flag 0x1), with no NPC on the map, reaches every stairs' trigger from every arrival
tile, and reaches `_5`'s stairs from all four warps in. Nothing of the puzzles is needed, so nothing of them is kept.
Two engine rules remain, described below, because neither runs from an event.

**The step limit, as it is now.** `UpdateAbyssalRuinsSteps` (`map_event.c`) counts each step the player takes on `_5`
to `_8`, in the player save (`PlayerSave_*AbyssalRuinsStepCounter`), so a save keeps the count. The count goes back to
0 on any map change to a zone that is not a floor, which means on leaving through an entrance, but not on the stairs
between floors. The stairs' scripted moves don't count as steps. Before each count, `CheckAbyssalRuinsStepEvent`
(`event_abyssal_ruins.c`) starts a script of `global_abyssal_ruins.s` by its global number, so removing the zone
scripts changed none of it:

- **Step 0**, the first step on `_5` after coming in: `AbyssalRuins_Global_ClickSound` (#2, 10471) plays a sound and
  shows "Click! The sound reverberates.". It also resets the walls' flags and works and moves NPCs 0 and 1, which no
  longer exist (`ActorSetGPosition` skips a missing actor).
- **Steps 100, 300 and 450**: "A dull sound came from far away.", "A dull sound echoed." and "The dull sound is
  close!" (#3 to #5). The camera shakes on the last two.
- **Step 500, and every step after it**: `AbyssalRuins_Global_TorrentWater` (#6, 10475) shows "It's a torrent of
  water!", plays a sound and shakes the camera. Then `CallDiving 2` surfaces the player in Undella Bay, with a spin, at
  the spot the game holds as the next zone: where they last dived in, or the spot an entrance's trigger set. It also
  resets the walls' flags and works.

All of it is vanilla's global text, and the torrent takes the player out from wherever they are inside. `_5` alone is
160 tiles across. **Whether it stays is the user's decision, not taken here, and nothing in it was changed.**

**Flash and Strength at the old walls** stay as the engine has them, pending the same decision. On `_7` the party menu
offers Strength at (40, 26) and (40, 27), since the placeholder party knows Strength. Using it shakes the camera and
shows "The wall moved, and you can proceed now!" (global #8), and the offer is back after the next "Click!" resets the
flag. Flash on `_6` does the same, but no placeholder Pokémon knows Flash. Both are C (`IsZoneAbyssalRuinsFlashRock`,
`IsZoneAbyssalRuinsStrengthRock`).

**Checks.** `stage_check.py` passes: every zone is a blank canvas, and every reserve names an entry of its
destination's file. The reachability check lists no ruins zone. Without Fly, `_5` reaches `_8` and back, and each
entrance reaches Undella Bay through its own trigger (`CallDiving in res/field/scripts/gauntlet_abyssal_ruins<N>.s:14`).
The built events archive shows each trigger under its Gauntlet label (`events_census.py --zones`). The built scripts
read back with each stairs' `RTReserveScript` naming the right arrival entry, followed by `MapChangeCore` to the right
floor, and each dive-out's `FieldSetNextZone 240, 1, x, 5, z` followed by `CallDiving 1`. The ROM builds with no
warnings, and the 95 Gauntlet tool tests pass. The step-limit box stays open until the user decides.

**Raised with the user.**

1. **The step limit**: keep it as vanilla's rule (as it is now), or switch it off with a thin Gauntlet hook in
   `UpdateAbyssalRuinsSteps` that keeps the count but starts no script. The implementer recommends switching it off:
   it shows vanilla lines, and it takes control away from the player after 500 steps in a zone that is meant to be
   explored and later designed. The count would stay for a stage to use.
2. **Flash and Strength at the old walls**: they belong with the step limit (engine rules that start vanilla's global
   scripts with vanilla lines, with no event). The recommendation is to switch both off in the same hook file.
3. **The entrances' underwater effect** (`StartUnderwaterEffect`, a plugin command in a map script): the spec drops
   every map script that isn't travel, so it is gone and the entrances are drawn without the shimmer. The
   recommendation is to bring it back as a one-line Gauntlet map script in each entrance, since the spec also wants the
   maps to look as they always did. It is cheap to add either way.

### 2026-12-01, the user's decisions, built by the implementer of ticket 15

The user decided all three questions as recommended.

1. **The step limit is off.** `src/gauntlet/gauntlet_abyssal_ruins.c` holds the rule:
   `GauntletAbyssalRuins_StartsStepScripts` returns FALSE. Its hook in `UpdateAbyssalRuinsSteps` (`map_event.c`,
   marked `// Gauntlet:`) skips `CheckAbyssalRuinsStepEvent` but keeps counting, so the "Click!", the three warnings
   and the torrent no longer start, and the count stays in the player save for a stage to use.
2. **Flash and Strength at the old walls are off.** `GauntletAbyssalRuins_OffersWallMoves` returns FALSE. Its hook
   (`event_hm_event.c`, marked `// Gauntlet:`) skips the ruins' block that offers them at the walls' spots. Nothing
   else offers them there: no ruins zone is in the Flash table (`res/field/flash/flash.json`), and no NPC boulder is
   left in the ruins. So the global scripts #7 and #8 can no longer start. The new file is registered after
   `gauntlet_script.c` in ov012's delinks; the map shows both functions linked.
3. **The underwater shimmer is back.** Each entrance's Gauntlet file has `GauntletAbyssalRuins<N>_Init_UnderwaterEffect`
   (entry 2, `StartUnderwaterEffect`, plugin 5, which these zones load). Its `init_gauntlet_abyssal_ruins<N>.s` and the
   events' `init_scripts` run it on reload (type 4) and on new load (type 3), as vanilla's two map scripts did, without
   the town map's flag. The built events archive shows both map scripts in each entrance.

Checks: the style check and clang-format are clean on the changed C, `compile_all` compiles all 1,794 files with no
warnings, the ROM builds, the stage check passes, and the 95 Gauntlet tool tests pass.

**2026-12-01, user.** Confirmed in the emulator: every check above holds.
