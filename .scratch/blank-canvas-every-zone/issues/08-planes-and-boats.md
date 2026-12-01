# 08: The planes and boats run

**What to build:** Every other trip between places that an NPC with a vehicle runs works both ways, free, in the
pattern ticket 07 set:

- the cargo plane between Mistralton City and Lentimas Town;
- the same plane between Mistralton City and the Nature Preserve, with no Permit needed;
- the boat between Castelia City and Liberty Garden;
- the boat between Castelia City and Unity Tower, and the tower's own elevator between its floors.

Where one NPC offers two destinations, as Mistralton's cargo service does, it asks which. Each trip keeps the vanilla
flight or sailing animation where vanilla has one.

Unity Tower's elevator lists its floors from the countries in the Wi-Fi history, which a new save does not have.
What the elevator offers on a new save is found here. If no floor can be reached, how the floor is picked is raised
with the user.

`travel-inventory.md` has the vanilla scripts, the NPCs' places, the targets and the conditions to drop.

**Blocked by:** 07.

**Status:** resolved

- [x] The cargo plane flies from Mistralton to Lentimas and back on a new save, with no story condition.
- [x] The cargo plane flies from Mistralton to the Nature Preserve and back, with no item needed.
- [x] The boat sails from Castelia to Liberty Garden and back.
- [x] The boat sails from Castelia to Unity Tower and back.
- [x] Unity Tower's elevator takes the player up and back down, and what it offers on a new save is written in this
      ticket's comments.
- [x] Every trip asks in Gauntlet's words, refusing does nothing, and each arrival fades in with the player in
      control.
- [x] Every script and message is Gauntlet's, and the stage check passes.
- [x] The reachability tool no longer lists the Nature Preserve, Liberty Garden or Unity Tower.
- [x] The branch builds.

**For the user to confirm in the emulator:**

- [x] One plane trip and one boat trip, there and back.

## Comments

### 2026-12-01, the implementer of ticket 08

**What was built: the plane and the two boats; the elevator waits for a decision.** Seven Gauntlet script files now
have two entries each: the departure of an NPC (entry 1) and the arrival from the other end (entry 2,
`Gauntlet<Zone>_Event_ArriveByPlane` or `_ArriveByBoat`). Each departure reserves its destination's arrival by label.
The NPCs are events of the seven zones' events files, with vanilla's id, model, facing and tile (Castelia 8's pilot on
vanilla's rail), and `"flag": 0`:

| Zone, NPC | Asks | Yes | Vanilla dropped |
| --- | --- | --- | --- |
| mistralton_city_3, id 6 (`OBJ_CODE_76`) at (14,17) | "Where would you like to fly?", a list of Lentimas Town, Nature Preserve, Cancel | `Call3DDemo 24`, then Lentimas 616,-5,305 facing 1 or the Nature Preserve 21,0,31 facing 0 | The `LENTIMAS_TOWN_JUNIPER_BIANCA_TALK_STATE` refusal, the `ITEM_PERMIT` check, `MISTRALTON_CITY_3_USED_CARGO_SERVICE`, the attendant's step |
| lentimas_town, id 7 (`OBJ_CODE_76`) at (617,303) | "Would you like to fly to Mistralton City?" | `Call3DDemo 25`, Mistralton 14,0,19 facing 1 | Nothing else |
| nature_preserve, id 0 (`OBJ_CODE_SKYLA`) at (19,34) | "Would you like to fly to Mistralton City?" | Mistralton 14,0,19 facing 1 (vanilla has no scene this way) | Nothing else |
| castelia_city_8, id 1 (`OBJ_CODE_PILOT`) on rail 0, front 0, side 4 | "Would you like to sail to Liberty Garden?" | `Call3DDemo 10`, Liberty Garden 295,1,748 facing 3 | Two greeting flags, `EVENT_FLAG_0x01be`, the walk onto the boat, the pilot's step on refusal |
| liberty_garden, id 0 (`OBJ_CODE_PILOT`) at (294,748) | "Would you like to sail to Castelia City?" | The boat's sound `SEQ_SE_VDEMO_02`, `MapChangeRail` Castelia 8, rail 0, front 2, side 11, facing 3 | The walk onto the boat |
| castelia_city_9, id 1 (`OBJ_CODE_76`) at (12,10) | "Would you like to sail to Unity Tower?" | `Call3DDemo 4`, Unity Tower 407,0,762 facing 2 | The test of the Wi-Fi history's country count and the player's own country, which refuses on a new save; the 3-item menu; the walk onto the boat |
| unity_tower, id 0 (`OBJ_CODE_76`) at (405,761) | "Would you like to sail to Castelia City?" | `SEQ_SE_VDEMO_02`, Castelia 9 12,0,11 facing 3 | The walk onto the boat |

No ends the script where the player stands; on Mistralton's list, Cancel and B do the same (B sets `0xfffe`). Every
arrival fades in and shows the place name. The arrivals at Castelia 8, Castelia 9, Liberty Garden and Unity Tower also
walk the player off the boat as vanilla's do (right 1, right 1, right 1, left 3), since the tile they land on is the
boat's. Mistralton has one arrival for both planes back, which land on the same tile. None of these zones' vanilla
scripts sets a map replacement, so there was nothing to decide about drawing a vehicle. The departures' boarding walks
are left out, as they depend on the side the player talks from; the screen fades out where the player stands. No
script reads or sets a flag, variable, item or money.

**Unity Tower's elevator on a new save: no floor can be reached.** Vanilla's elevator attendant
(`UnityTower2_Npc_ElevatorAttendant`) opens the floor select (`UnityTowerCallFloorSelect`, overlay 311). It lists 130
floors, one per country, and only a floor whose country is marked met in the survey save can be chosen
(`UnityTowerFloorSelect_Setup`, `UnityTowerFloorSelect_ListRun`). The survey save starts cleared
(`UnityTower_InitSurveySave`), and the only code that marks a country met is `UnityTower_MarkCountryMet`, called when
a visitor is registered from a trade or the GTS (`player_unity_tower_register.c`). So on a new save every floor reads
as empty, the only working choice is Return, and the floor room `ZONE_UNITY_TOWER_3`, which has no warp, cannot be
reached. The elevator is not built; how the floor is picked is raised with the user. What the floor changes: the floor
room is one zone for every floor. The floor chosen only picks which visitors (`UnityTowerSetFloor`) the room's map
script shows, and that script and the visitors are gone on a blank canvas. The recommendation is a plain trip: the
attendant at unity_tower_2 asks one yes or no question and takes the player to `UNITY_TOWER_3` 10,0,5 with vanilla's
elevator sounds, with no floor select. The room's attendant (vanilla npc 6 at (9,7)) asks one question back down to
`UNITY_TOWER_2` 14,0,5.

**Checked by tools.** The build passes with no warnings (no C changed). The stage check passes. The events census of
the built archive lists the one NPC of each of the seven zones under its Gauntlet label. The built script binaries,
read back: each departure has `RTReserveScript 2`, the destination's arrival, and the map change above with the
destination's zone number. The planes and Castelia's boats have their `Call3DDemo`, and Mistralton's list has its
three `ListMenuAdd` of messages 1 to 3 of its bank. Every message `#define` exists in the generated headers. The
reachability check (ticket 06, merged from `gauntlet`) no longer lists the Nature Preserve, Liberty Garden or Unity
Tower; of Unity Tower's place, only the floor room `ZONE_UNITY_TOWER_3` is left. (Reached since the elevator, below.) `--no-fly` with `--from` each end
finds each trip both ways. All 89 Gauntlet tool tests pass. Not seen: the trips themselves, the scenes, the list
menu's look and the fade in, which are the user's emulator boxes.

**Docs.** `docs/scripts.md`'s trip pattern now covers an arrival that walks the player off a boat, and a list menu
where one NPC offers several destinations.

### 2026-12-01, the implementer of ticket 08: Unity Tower's elevator

**The user's decision (2026-12-01).** Keep Unity Tower's floor select, and make every floor selectable whatever the
Wi-Fi history holds. This replaces the recommendation above.

**What was changed.**
- **The game's C, one thin Gauntlet change:** `EventUnityTowerFloorSelect_Create` (`src/field/script/script_command_unity_tower.c`)
  marks all 232 countries as visited in the floor select's parameter. It no longer asks `UnityTower_HasMetCountry`.
  The floor select app opens a floor when its country is marked visited, so all 130 floors show their country and can
  be chosen on a new save. Which floors are open comes from this parameter, not from data, so the change is in C. The
  latest visitors' marks still come from the survey save, and a new save has none.
- **`gauntlet_unity_tower_2.s`:** the attendant asks "Would you like to take the elevator up the tower?" Yes fades out
  and opens vanilla's floor select (`UnityTowerCallFloorSelect 1, ...`). Leaving the floor select fades back in where
  the player stands. A floor chosen is recorded with `UnityTowerSetFloor`, as vanilla does. Then the departure plays
  vanilla's elevator sound and reserves `GauntletUnityTower3_Event_ArriveByElevator`. It changes the map to
  `UNITY_TOWER_3` 10,0,5 facing down and, as vanilla does, goes on in the floor room: it fades in, waits 60 frames for
  the ride and rings the bell. The arrival then opens the elevator's door (the map prop at 10,6), walks the player out
  two tiles and closes the door, as vanilla's `UnityTower3_Event_ElevatorArrive` does.
- **`gauntlet_unity_tower_3.s`:** the attendant asks "Would you like to take the elevator down to the entrance?" Yes
  goes down the same way to `UNITY_TOWER_2` 14,0,5, whose arrival opens the door at 14,6, walks the player out two
  tiles and closes it.
- **Dropped from vanilla:** the dialogue and the walks into the elevator, `EVENT_WORK_UNITY_TOWER_ELEVATOR_STATE`
  (read only by the floors' map scripts, which Gauntlet doesn't run), and the floor room's "another floor" choice.
  The way back is down to the entrance only, as decided.
- **The attendants:** unity_tower_3's is vanilla's npc 6 at (9,7), facing down. unity_tower_2's is vanilla's npc 0, but
  at (13,10) facing right, where vanilla's map script puts him on every entry but by the elevator. His event tile,
  (14,11), is the one walkable tile between the hall and the elevator (the floor's `terrain_0.csv`). Standing there,
  he would shut a player who comes back down between him and the elevator.

**Checked by tools.** The build passes with no warnings, and compile_all compiles all 1,793 files. The style check and
clang-format pass on the changed C. The stage check passes, and all 91 Gauntlet tool tests pass. The events census
lists both attendants under their Gauntlet labels. The built binaries hold `UnityTowerCallFloorSelect 1, 0x8011,
0x8012, 0x8010`, `UnityTowerSetFloor 0x8012, 0x8011`, `RTReserveScript 2` and the map changes above. Every message
`#define` exists. The reachability check no longer lists `ZONE_UNITY_TOWER_3`, and `--no-fly` finds the elevator both
ways. Not seen: the floor select's list with every floor open, the door animation and the ride. Those are for the
emulator.

**2026-12-01, user.** Confirmed in the emulator: every check above holds.
