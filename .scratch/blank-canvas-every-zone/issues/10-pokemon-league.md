# 10: The Pokémon League can be entered, crossed and left

**What to build:** The player can walk every room of the Pokémon League and come back out, with nobody in it and no
battle.

- **The way in.** Vanilla's last step from Victory Road into the League is a trigger script, with a camera move and
  an arrival script in the League. Gauntlet's does the same walk.
- **The statue lift.** The statue in the plaza takes the player down to the champion's side, and vanilla needs all
  four Elite Four members beaten first. Gauntlet's needs nothing. The way back up works too.
- **The four rooms.** Each Elite Four room has a pad back to the plaza, which vanilla arms only after the battle, and
  a second trigger that changes the room as the player walks in. Gauntlet's pads always work. What each second
  trigger must do for the room to be crossed is found here and kept, without the member and without a battle.
- **The champion's room** can be entered and left. The Hall of Fame beyond it is an activity room and stays out of
  reach.
- **Caitlin's room.** Its gimmick hides an NPC when the room loads, and that NPC no longer exists, so it writes
  through a null pointer. The gimmick is guarded so that a missing actor is skipped.

- **Victory Road's boulders.** Decided by the user on 2026-12-01 (ticket 04's comments have the finding): match
  vanilla Black 2. A Gauntlet map script of `victory_road_20` sets only
  `EVENT_FLAG_VICTORY_ROAD_HIDE_BOULDER_AND_ACE_TRAINERS_B` when the zone loads, so boulders 2 and 3 are hidden and 0
  and 1 show, as vanilla's map script did on Black 2. (Corrected on 2026-12-01 from `_A`, which came from ticket 04's
  misreading; see the comments.)

The League's Pokémon Center already has its nurse from ticket 04. `travel-inventory.md` has the vanilla scripts, the
events and what is not yet traced.

**Blocked by:** 07.

**Status:** resolved

- [x] Walking up Victory Road's last stretch takes the player into the League, in control, on a new save.
- [x] The statue takes the player down with no condition, and the player can come back up.
- [x] Each of the four rooms can be entered, walked to its far end and left by its pad to the plaza.
- [x] The champion's room can be entered and left, and the Hall of Fame cannot be reached.
- [x] Entering Caitlin's room writes through no missing actor, and its guard is a Gauntlet change marked as one.
- [x] No battle starts anywhere in the League.
- [x] On a new save, `victory_road_20`'s boulders 2 and 3 are hidden and 0 and 1 show, by a Gauntlet map script.
- [x] What each room's second trigger does, and what Gauntlet's keeps of it, is written in this ticket's comments.
- [x] Every script and message is Gauntlet's, and the stage check passes.
- [x] The reachability tool no longer lists any League zone but the Hall of Fame.
- [x] The style check and clang-format pass on the C files changed, and the branch builds with no compiler warnings.

**For the user to confirm in the emulator:**

- [x] Fly to the Pokémon League, take the statue down and come back up.
- [x] Enter one Elite Four room, cross it and leave by its pad.

## Comments

### 2026-12-01, the implementer of ticket 10

**Built.** Gauntlet scripts in `gauntlet_victory_road_2.s`, `gauntlet_pokemon_league.s`, `_2.s`, `_3.s` and `_5.s` to
`_8.s`, map scripts in `init_gauntlet_pokemon_league_5.s` to `_8.s`, and their events copied from vanilla's (position,
size, rail) with the Gauntlet label. No message was needed: nothing in the League asks a question, as vanilla's statue
doesn't. The stage check's rule needed no widening, since the lift (`CallLeagueLiftWarp`) and the pads
(`MapChangeWarpPad`) fade out and in by themselves and reserve no script; only Victory Road's departure reserves one.

- **The way in.** `GauntletVictoryRoad2_Trigger_EnterLeague`, on vanilla's rail trigger, does vanilla's camera rise and
  eight steps up, then reserves `GauntletPokemonLeague_Event_ArriveFromVictoryRoad` and changes the map to the League
  at 32,0,60 facing up. The arrival is vanilla's `PokemonLeague_Event_CameraPlaceName` as it was: the camera looks up at
  the League while the place name shows, comes down, and the player walks three steps. Vanilla's outside scripts (the
  two veterans, the challenge warning trigger, resetting the Elite Four's flags) are not kept.
- **The statue lift.** `GauntletPokemonLeague2_Bg_Statue` calls `CallLeagueLiftWarp` with no condition. Vanilla's
  plaza also hid the lift's building model and replayed it rising (`PokemonLeague2_Event_LiftAnimation`) whenever a flag
  that the League's outside sets was on; that is not kept, and the model stands as it is.
- **The way back up.** Vanilla has none: the background event at the bottom says "It seems you can't go back until you
  win." `GauntletPokemonLeague3_Bg_LiftUp`, on that event, warps the player to the plaza at 31,48, where the Elite
  Four's pads land them, with the pads' spin out and in. It asks nothing, as the statue at the top doesn't.
- **The pads** always work: each pad's trigger is vanilla's tile with value 0 of local work 0x0A, which vanilla set to
  555 once the member was beaten and which nothing sets now. The pad's building model plays its glowing loop when the
  room loads (vanilla played it once the member was beaten), so it looks armed.
- **The champion's room** needs nothing. Its six triggers ran Iris's entrance (the first time) and otherwise "Whaa?!
  Where are you going?" with a step back up, which kept the player from leaving; with them gone, the player walks up
  the stairs and back down to its warp to the lift's bottom. The Hall of Fame is reached only by Iris's battle script,
  so it is out of reach. `ZONE_POKEMON_LEAGUE_4` is not the Hall of Fame (that is `_10`) but an unused zone of the
  champion's side's matrix, already on ticket 06's out-of-reach list.
- **Caitlin's room.** `GimmickCaitlin_ShowSavedState` (`src/field/gimmick/gimmick_league_caitlin.c`) hid actor 0 with
  the null pointer `FindFieldActor` returns when Caitlin isn't there; it now hides her only if she is, marked
  `// Gauntlet:`. Its save state (model 5 never played) makes it take that branch on every load. Three other room
  events take actor 0 too and would write through null: `CallShauntalRoomChangeEvent`, `CallMarshalPlatformEvent` and
  `DropCaitlinActor`. No Gauntlet script calls them, so they are not guarded.
- **No battle.** No League zone has an NPC but the Pokémon Center's nurse, and no Gauntlet script starts a battle.

**Each Elite Four room's second trigger.** Each room is a rail map (`ZONE_RAIL_ASSIGNMENTS`): the door and the top of
the room are grid, and the stairs between them a rail, lines 1 and 2 from the door (and 3 in Shauntal's room) and line
0 at the top. The second trigger is on line 0, one tile before the top. The player switches from the rail to the grid by
walking off the rail's end where the tiles allow it (`FieldMapControlHybrid_UpdateNoGrid`), which needs no script.

| Room | Vanilla's second trigger | Gauntlet's keeps |
| --- | --- | --- |
| Shauntal (`_5`) | `DisableRailLines 1`, `SetCamera 1`, the wall opening with a fade and fog (`CallShauntalRoomChangeEvent 37`, which takes actor 0), two models (`CallShauntalModels6And9Event`) | `DisableRailLines 1`, `SetCamera 1` |
| Grimsley (`_6`) | `DisableRailLines 2`, `SetCamera 2`, the room's models and sounds (`PlayGrimsleyModel0Animation 1`, `PlayGrimsleyGroup 1`) | `DisableRailLines 2`, `SetCamera 2` |
| Marshal (`_7`) | `DisableRailLines 3`, `SetCamera 3`, a step back, the room's models, Marshal lowered on a platform (`CallMarshalPlatformEvent`, which takes actor 0) and a move of actor 0 | `DisableRailLines 3`, `SetCamera 3` |
| Caitlin (`_8`) | `DisableRailLines 4`, `SetCamera 4`, the room's models (`PlayCaitlinModels34Or5 1`, `CallCaitlinModel1Event`, `PlayCaitlinModel0`), Caitlin dropped from above (`DropCaitlinActor 0, 15`) | `DisableRailLines 4`, `SetCamera 4` |

All four set local work 1 to 1, which stops the trigger, and so do Gauntlet's.

- `DisableRailLines N` disables the stairs' lines (1, 2, and 3 in room 1, `PokemonLeague_DisableRailLines`), so that
  the player can't walk back down: vanilla's "no turning back". It is not needed to reach the top.
- `SetCamera N` sets the camera that the field loads when the player steps onto the grid (`FieldCamera_SetDefaultsIndex`
  with 0x1C to 0x1F; `FieldMapControlHybrid_SetMode` loads it). Without it the top of the room would have the zone's
  camera, the door's. With it and the stairs open, walking back down would leave the door with the top's camera.
- So Gauntlet's keeps both: the top of the room has its camera, and the pad, which always works, is the way out, as
  vanilla had it once the member was beaten. Every model animation, of both triggers, is the member's entrance and is
  dropped, along with the first trigger (`…Model`/`…Group`/`…Models`, by the door).
- The map script on a new load (`…_Init_Load`, vanilla's `…_Init_SetCamera`) disables the lines and sets the camera
  again once local work 1 is 1, so that both hold after the field reloads; vanilla's also placed the member and played
  Caitlin's ambience, which are not kept.

**Checks.** `python3 configure.py && ninja` builds; `compile_all.py --version b2_us` compiles all 1,793 files with no
warning; the stage check passes (615 zones, 1 stage); the 91 Gauntlet tests pass, after merging `gauntlet` with
tickets 05 and 06. The style check and clang-format pass on
`gimmick_league_caitlin.c`. The built archive (`events_census.py --zones`) shows every League event under its Gauntlet
label, and the built scripts read back: Victory Road 2's departure is `RTReserveScript 1` then `MapChangeCore 136, 32,
0, 60, 0`, script 1 of the League's file being the arrival, and the way back up `MapChangeWarpPad 137, 31, 48, 0`. The
reachability check (ticket 06) lists no League zone, where it listed `_3` and `_9` before (`_4` and `_10` are on
its list), and `--no-fly --from
ZONE_VICTORY_ROAD_2` reaches the League and the lift's bottom, `--from ZONE_POKEMON_LEAGUE_9` the plaza. It does not
reach the League's outside from the plaza without Fly, since the plaza's door is a warp to wherever the player came in
(zone 65535), which the tool doesn't follow.

What only the emulator shows: that the camera rise and the arrival look right, that the stairs stay closed and the top
of each room has the right camera, that a room looks right with its member's models never played, and that the spin
from the lift's bottom lands on the plaza's tile.

### 2026-12-01, the implementer of ticket 10: Victory Road's boulders

**The correction.** The decision was to match vanilla Black 2; the ticket's flag letter, `_A` (boulders 0 and 1
hidden), came from ticket 04's misreading, which predates ticket 07's fix of `docs/scripts.md`. Vanilla's map script
(`victory_road_20.s`, `L_0014`) compares the version with 23, `VERSION_BLACK2`, and `VMJumpIf CMP_STACK` jumps when the
comparison is false (`ScriptCommand_Vm_VMJumpIf` jumps when the popped value is not 1). So on Black 2 it falls through
to `FlagSet …_B` and jumps to `…_A` only on White 2: vanilla Black 2 hid boulders 2 and 3 (x 27, z 10 and x 33, z 7)
and showed 0 and 1 (x 31, z 9 and x 25, z 8), the reverse of what ticket 04 wrote. The user confirmed `_B`, and the
ticket's text and box now say so.

**Built.** `GauntletVictoryRoad20_Init_HideBoulders` sets `EVENT_FLAG_VICTORY_ROAD_HIDE_BOULDER_AND_ACE_TRAINERS_B`
and nothing else. It runs on the zone's init and new load (`init_gauntlet_victory_road_20.s` and the events'
`init_scripts`, types 2 and 3), as vanilla's `VictoryRoad20_Init_Setup` and `_Load` did.

**Warps 6 to 8, left in place.** On Black 2 vanilla's script also moved warps 6 to 8 (to `ZONE_VICTORY_ROAD_25`) out of
the map. They share their tiles with warps 3 to 5 (to `ZONE_VICTORY_ROAD_19`), and the engine takes the first warp
that matches the tile (`GetWarpAtPosition` and `GetWarpIDByPlayerPositionRail` in `src/field/event/event_data_system.c`
return the lowest index), so those tiles lead to Victory Road 19 either way, as on vanilla Black 2. Victory Road 24
and 25 are reachable anyway from Victory Road's outside by their own warps (reachability check, `--why`). Warps 6 to 8
still serve as the arrival points of Victory Road 25's warps 3 to 5 into this zone, which moving them away would put
off the map. So moving them would change nothing a player can reach, and they stay. `victory_road_18.s` has the same
version switch for its warps 2 and 3 (to Victory Road 25 and 24, behind warps 0 and 1 on the same tiles); it is not
this ticket's, and the same reading applies.

**2026-12-01, user.** Confirmed in the emulator: every check above holds.
