# 06: Aspertia City's outdoor zone is a blank canvas

**What to build:** The town the player spawns in holds nothing vanilla. No NPC, sign, trigger, item ball, hidden item
or map script remains, so nobody stops, follows or talks to the player, and walking anywhere starts nothing. Every
door still opens: the seven warps to the gate, the houses and the Pokémon Center are kept. The stage's edge is real:
Route 19 lies directly north of the city in the overworld, and the player must not be able to walk there around the
gate.

The C code starts some of this zone's scripts by number within its script file, so with the header pointing at the
Gauntlet file those numbers mean other scripts. The post-credits ending is one known case.

**Blocked by:** 05.

**Status:** resolved

- [x] The zone is disconnected: its header names its Gauntlet script file and text bank, and its vanilla ones are
      unchanged.
- [x] Its events hold only its seven warps.
- [x] Its map script table starts nothing.
- [x] The stage check of ticket 04, where it exists, reports nothing for this zone.
- [x] Every place where the C code starts one of this zone's scripts by number is listed in this ticket's comments,
      and none of them can run a wrong script from inside Stage 1.
- [x] Whether the terrain's collision closes the border with Route 19 is checked in the data, and the finding is
      written in this ticket's comments. If the border is open, closing it is raised with the user before any map is
      changed.
- [x] The branch builds.

**For the user to confirm in the emulator:**

- [x] Walking the whole town starts nothing vanilla, and no NPC, sign or item is in it.
- [x] Every door opens: the gate, the Pokémon Center and each house.
- [x] Route 19 cannot be reached on foot around the gate.

## Comments

**2026-11-30, agent.** Built on `gauntlet` with `tools/gauntlet/disconnect_zone.py ZONE_ASPERTIA_CITY`. The header
names `SCRIPTS_GAUNTLET_ASPERTIA_CITY` and `SCRIPT_TEXT_GAUNTLET_ASPERTIA_CITY`, the files ticket 03 reserved, and
`aspertia_city.s` and `aspertia_city.txt` are unchanged. The events lost 21 background events, 14 NPCs, 9 triggers and
3 map scripts, and keep the 7 warps: the gate, houses 2, 3, 5, 7 and 9, and the Pokémon Center. The stage check no
longer lists the zone, and the ROM builds.

**The gimmick (53) is left in place for now, and whether to keep it is the user's decision.** `field/gimmick/gimmick_aspertia_city.c` loads four seasonal models hidden and with
their animations stopped, and a BG picture that nothing loads until asked. Only script plugin 14's commands
(`AspertiaCity_PlaySeasonModel`, `AspertiaCity_RequestBG`) show them, and only vanilla Aspertia scripts use those
commands, for the opening. With the zone disconnected, nothing shows them, so the town looks as it did. The gate's
gimmick was removed because it drew on the wall by itself. This one draws nothing by itself, and Gauntlet could
use it in a cutscene later. Removing it means dropping the zone from `zone_gimmicks.json`, as ticket 03 did for the
gate.

**The C code that starts scripts by number.** The code is 100% C, so a grep finds every call. A script number from 1 to
1999 means that entry of the current zone's script file (`FieldScript_ResolveSCRID`). From 2000 up, it is a global
script. Every call to `EventScriptCall_Create`, `_Start`, `_Replace` and `FieldScript_Run` was read. Most pass global
numbers, or numbers that come from a zone's events, which are now Gauntlet's. The ones that pass a zone's own number:

| Where | Script | Zone it runs in | From inside Stage 1 |
| --- | --- | --- | --- |
| `field/event/event_game_clear.c`, `GAME_CLEAR_STATE_SCRIPT_ENDING_B` | 0x20, `AspertiaCity_Event_AspertiaCutscene` | `ZONE_ASPERTIA_CITY` (427), after the warp of `GAME_CLEAR_STATE_WARP_ENDING_B` | Cannot happen. The ending is started only by the script command behind `EventGameClear_Create` (`script_command_proc_field.c`), which only the League's scripts use. No Stage 1 script does. |
| `field/event/event_game_clear.c`, `GAME_CLEAR_STATE_SCRIPT_ENDING_A` | 1 | zone 0x8b (139), the League | Cannot happen. Same ending, and a zone outside the stage. |
| `field/event/event_map_change.c`, `EventFieldFirst_Callback` | 0x1d, 0x1e | `ZONE_ASPERTIA_CITY` | Cannot happen. Ticket 02 removed both calls. |
| `field/event/event_battle_lose.c` | 2 | the respawn zone | Cannot happen. It runs only when the respawn is the League's Pokémon Center (`IsReturnLocationNonLeaguePokemonCenter`). Otherwise the call is global 2001. The new game sets the respawn to Aspertia's (`FieldSetTeleportZone 18`, `ZONE_ASPERTIA_CITY_POKEMON_CENTER`), and entering that zone sets it again. |
| `field/event/event_pleasure_boat.c` | 1 | the pleasure boat | Cannot happen. Another zone. |
| `field/gimmick/gimmick_gym_insect.c` | 1, and a ride's script plus 1, 2 or 4 | Castelia's gym | Cannot happen. Another zone's gimmick. |
| `field/gimmick/gimmick_roller_coaster.c` | 6, 7, 10, 11, 12 (`SCRIPT_RIDE_*`, `SCRIPT_INTRO_*`) | Nimbasa City's roller coaster, zone 585 | Cannot happen. Another zone's gimmick. |
| `entralink/entree_forest/entree_forest_first_warp.c` | 0xe | the Entralink hub (`IsZoneEntralinkHub`) | Cannot happen. Another zone. |

The rest, where the number is a variable, take it from data that the wipe emptied or from another zone. That covers
events, actors and map scripts in `map_event.c`, `script_system.c` and `rail_loader.c`, the reserved script (set only
by a script command), the Abyssal Ruins' table, and the musical theater. So no C call can run a wrong script inside
this zone in Stage 1. The game-clear row is the one to remember once a stage after the League exists: the Gauntlet
file would then need a script at entry 0x20, or the call moved.

**The border with Route 19 is closed by collision, so no map changes.** In `MAP_MATRIX_OVERWORLD`, Aspertia City is
the cells at row 22 and 23 of column 1 (chunks `OVERWORLD_2_MAP01_22` and `_23`, tiles x 32 to 63, z 704 to 767).
Route 19 is the cell north of row 22 (`MAP01_21`). The cells beside the city have no map. No map replacement
(`replacements.json`) touches the three chunks. A flood fill over `terrain_0.csv` from the fly position (47, 762)
crossed every tile the engine doesn't treat as solid: `MapTile_BlocksCollision`, collision flag or invalid class.
That counts ledges and water as open and ignores heights, so it can only overstate where the player can go. It
reaches 622 tiles, and none north of z 709. Row 708 is solid from x 32 to 63 except at x 57, and the gate's door (x 52 to 54, z 710)
is the only way north. The one open strip that touches the border, x 57 from z 704 down to a small patch at z 716, is
walled off from the town. Route 19's tile at (57, 703) is solid, so that strip connects to nothing. Where Route 19's
bottom row is open (x 32 to 43 at z 703), Aspertia's top row is solid.

**2026-11-30, user.** Confirmed in the emulator, on the ROM of `1f814ccd4c`, that the town works: walking it
starts nothing and no NPC, sign or item is in it, every door opens, and Route 19 cannot be reached around the gate.
The interiors' vanilla NPCs are tickets 07 and 08's. Whether to keep the gimmick is still open.

**2026-12-01, corrections (ticket 17 of `.scratch/blank-canvas-every-zone/`).** Two readings in the table and the
paragraph after it are wrong. Neither changes the conclusion for Stage 1, since no Stage 1 script can set the
respawn index and the Abyssal Ruins are not in Stage 1, but nobody should build on them:

- **The whiteout's script 2 belongs to Nuvema Town's respawn, not the League's.** `event_battle_lose.c` starts the
  respawn zone's script 2 when `IsReturnLocationNonLeaguePokemonCenter` is false, that is when the return index equals
  `GetLeaguePokemonCenterReturnLocationIdx()`, which returns 1 (`field/map/map_replace.c`). Index 1 is entry 0 of
  `RESPAWN_ZONE_INFO` (`GetActualRespawnZoneIdx` subtracts 1, `field/encounter/encounter_respawn_zone.c`), which is
  Nuvema Town's, not the League's Pokémon Center as the row says. Only a script can set that index
  (`FieldSetTeleportZone`). So the
  row should read: runs only when the respawn index is 1, Nuvema Town's, which only a script sets; a Gauntlet stage
  that gives that respawn needs an entry 2 in the respawn zone's Gauntlet file, or the call changed.
- **The Abyssal Ruins' table holds global script numbers, not a zone's own.** `ABYSSAL_RUINS_DULL_SOUND_SCRIPTS` in
  `field/event/event_abyssal_ruins.c` gives 0x28e7 to 0x28eb (10471 to 10475), scripts of `global_abyssal_ruins.s`,
  not numbers that come from emptied data. The paragraph above lists the table among the variable numbers; it belongs
  with the global ones. Since 2026-12-01 the step limit that starts them is off (ticket 15 of the blank canvas for
  every zone).
