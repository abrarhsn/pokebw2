# The travel inventory

Gathered by an agent on 2026-11-30 for `spec.md`, read-only. It lists every vanilla script that moves the player, what
runs it, what it tests and what it needs, and what each gym and dungeon needs to be crossed. Vanilla events were read
from `origin/main`, since this branch has already emptied Aspertia's. Scripts are `res/field/scripts/<file>.s`, events
`res/field/events/<zone>.json`. An entry's number is its place among its file's `ScriptEntry` lines, from 1.

Method: all 1,313 script files were parsed for map-changing commands, and jumps, calls and fall-through were followed
to attribute each command to its entries; entry labels were matched against every events file. What is marked
"inferred" was not read in code or run.

## What matters most

- **A zone script's ID is its entry number.** `RTReserveScript` before a map change runs entry N of the *target*
  zone's script file on arrival. A departure fades out and the arrival script fades in, so a trip whose arrival
  entry is missing is inferred to leave the screen black. Every kept trip needs an arrival script in the target
  zone's Gauntlet file, reserved by its Gauntlet number.
- **The engine starts some entries by number,** so those keep their numbers: Castelia's gym (entries 1 to 5 of the
  gym, 1 and 2 of its second zone) and Nimbasa's roller coaster zone (6, 7, 10, 11, 12).
- **A boulder's saved position is keyed by zone and NPC id** (`RELOADABLE_STRENGTH_ROCKS`, `src/field/actor/actor.c`,
  65 rows matching the 65 event boulders). A kept boulder must keep its vanilla id.

## Commands that change the map

`MapChangeCore` (133 uses), `MapChangeWarp` (36), `MapChangeWarpPad` (21), `MapChangeQuicksand` (2), `MapChangeRail`
(1), `MapChangeFlyWarp` (1), `MapChangeUnionRoom` (1), `MapChangeEntreeForest` (7), `ElevatorChangeMap`,
`CallLeagueLiftWarp`, `MistraltonGymFireCannon`, `CallDiving` (0 dives in, 1 and 2 dive out), `HiddenHollowCallWarpIn`
and `HiddenHollowCallWarpOut`, `CallEntralinkWarpOut`, `FunfestMissionStart`, `MusicalCall`, `CallGameClear`, and the
Black Tower plugin's `ChangeRoom` and `ChangeFloor`. `MapChangeFake` and `MapChangeWarpRail` are never used. The
Battle Subway plugin changes no map itself.

The scripts fall into four classes: 15 travel between places (T), 95 traversal inside a place (I), 58 entries into
or out of an activity room (F) and 43 story warps (S), 211 in all.

## T: travel between places

| File, entry | Run by | Target | Conditions and side effects | Also needs |
| --- | --- | --- | --- | --- |
| `virbank_city_5.s` `VirbankCity5_Npc_FerryAttendant` #3 | virbank_city_5 npc 2 (model 359) at (6,3), hidden by `VIRBANK_CITY_5_HIDE_FERRY_ATTENDANT`, which story clears | `CASTELIA_CITY_10` 12,0,10 | Yes/No; `Call3DDemo 26` | 3 messages; arrival `CasteliaCity10_Event_ShowPlaceName` #3, which reads `CASTELIA_CITY_10_ARRIVE_BY_SHIP_STATE`. Map replacement event 3, which draws the ship at Castelia's pier, is set by the story's first crossing (`VirbankCity5_Npc_RivalFerry`), not by this script, and cleared by `pwt_2.s` (corrected by ticket 07) |
| `castelia_city_10.s` `CasteliaCity10_Npc_FerryAttendant` #1 | castelia_city_10 npc 0 (model 359) at (11,10) | `VIRBANK_CITY_5` 6,0,5 | Yes/No only | 3 messages; arrival `VirbankCity5_Event_FadeIn` #5 |
| `mistralton_city_3.s` `MistraltonCity3_Npc_CargoService` #6 | mistralton_city_3 npc 6 (model 76) at (14,17) | `LENTIMAS_TOWN` 616,-5,305 or `NATURE_PRESERVE` 21,0,31 | Refuses while `LENTIMAS_TOWN_JUNIPER_BIANCA_TALK_STATE` is 0; the Nature Preserve needs `ITEM_PERMIT`; `Call3DDemo 24` | Moves npc 6; 6 messages; arrivals `LentimasTown_Event_FadeInFromPlane` #9 and `NaturePreserve_Event_FadeIn` #3 |
| `lentimas_town.s` `LentimasTown_Npc_CargoPilot` #8 | lentimas_town npc 7 (model 76) at (617,303) | `MISTRALTON_CITY_3` 14,0,19 | Yes/No; `Call3DDemo 25` | 3 messages; arrival `MistraltonCity3_Event_FadeIn` #11 |
| `nature_preserve.s` `NaturePreserve_Npc_PilotReturn` #2 | nature_preserve npc 0 (`SKYLA`) at (19,34) | `MISTRALTON_CITY_3` 14,0,19 | Yes/No only | 3 messages; same arrival #11 |
| `castelia_city_8.s` `CasteliaCity8_Npc_PilotLibertyGarden` #3 | castelia_city_8 npc 1 (`PILOT`), on a rail | `LIBERTY_GARDEN` 295,1,748 | Two flags only pick the greeting; Yes/No; `Call3DDemo 10` | Moves npc 1 on refusal; 5 messages; arrival `LibertyGarden_Event_FadeIn` #11 |
| `liberty_garden.s` `LibertyGarden_Npc_PilotReturnToCastelia` #1 | liberty_garden npc 0 (`PILOT`) at (294,748) | `MapChangeRail CASTELIA_CITY_8` 0,2,11 | Yes/No only | Moves npc 0; 3 messages; arrival `CasteliaCity8_Event_ShowPlaceName` #4 |
| `castelia_city_9.s` `CasteliaCity9_Npc_AttendantUnityTower` #2 | castelia_city_9 npc 1 (model 76) at (12,10) | `UNITY_TOWER` 407,0,762 | The Wi-Fi history's country count and the tower's visitor country gate the menu; a 3-item list menu; `Call3DDemo 4` | 5 messages; arrival `UnityTower_Event_FadeIn` #1 |
| `unity_tower.s` `UnityTower_Npc_ShipAttendant` #2 | unity_tower npc 0 (model 76) at (405,761) | `CASTELIA_CITY_9` 12,0,11 | Yes/No only | Moves npc 0; 3 messages; arrival `CasteliaCity9_Event_ShowPlaceName` #3 |
| `global_gear_station_agent.s` `GearStationAgent_Global_AnvilleTrain` #11, and `…TriggerAnville` #12 | gear_station_9 npc 0 (`DEPOT_AGENT`) at (12,15), and a trigger at (12,14), 1 by 4 | `ANVILLE_TOWN` 22,0,54 | Yes/No; sets a daily work | Moves actor 0; Subway plugin `Tool 23` and `19`; messages by number from the global file's bank; fades in itself |
| `anville_town.s` `AnvilleTown_Npc_DepotAgentGoToNimbasa` #8 | anville_town npc 2 (`DEPOT_AGENT`) at (22,52) | `GEAR_STATION_9` 16,0,14 | Yes/No only | Moves npc 2; 3 messages; arrival is global `GearStationAgent_Global_ReturnFromSubway`, which uses Subway plugin `Tool 23`, `13` and `24` |
| `gear_station.s` `GearStation_Trigger_WarpToNimbasa` #4 | gear_station trigger on a rail | `MapChangeWarp NIMBASA_CITY` 422,459 | None. It puts the player on rail component 6 and asks for the lens flare | Arrival `NimbasaCity_Event_PlaceName` #7. It is a trigger because the station's ninth warp has no destination and only receives Nimbasa's |
| `victory_road_2.s` `VictoryRoad2_Trigger_EnterLeague` #1 | victory_road_2 trigger on a rail | `POKEMON_LEAGUE` 32,0,60 | None; a camera move | Arrival `PokemonLeague_Event_CameraPlaceName` #7 |
| `global_field_move.s` `FieldMove_Global_DivePrompt` #12 | No event: the engine starts it from the tile | `CallDiving 0` | A flag; Yes/No | Global text only |

## I: traversal inside a place

| File, entry | Run by | Target | Conditions and side effects | Also needs |
| --- | --- | --- | --- | --- |
| `global_elevator.s` `Elevator_Global_CasteliaTable1` to `7` (#1 to 7) and `…CasteliaMenu1` to `7` (#8 to 14) | Background events at x 6 (table) and x 7 (menu). Set 1: castelia_city_15, 16, 17. Set 2: 18, 19. Set 3: 20, 21. Set 4: 23, 24. Set 5: 25, 30, medal_office. Set 6: 26, 27. Set 7: 28, 29 | `ElevatorChangeMap`, the floor chosen | A floor menu only | The door prop's animation; global text; no arrival script |
| same file, `Elevator_Global_DriftveilTable1` to `4` (#15 to 18) and `…DriftveilMenu1` to `4` (#19 to 22) | Background events at x 2 and x 3. Set 1: driftveil_city_2, 9, 10. Set 2: 3, 11, 12. Set 3: 4, 13, 14. Set 4: 5, 15, 16 | same | same | same |
| `global_examine_flag.s` #1 to 20, one per grotto | Background events in floccesy_ranch_2, route_5, lostlorn_forest, route_6 (2), route_7, route_13 (2), route_9, giant_chasm_3, route_22, route_23, abundant_shrine (2), pinwheel_forest_2, pinwheel_forest, route_3 (2), route_2, route_18 | `HiddenHollowCallWarpIn` | Yes/No; sets an "examined" flag | Global text |
| `hidden_grotto.s` `HiddenGrotto_Trigger_WarpOut` #5 | hidden_grotto trigger at (15,27), where the player arrives, of type 2: it fires when the player walks down from that tile (corrected by ticket 14) | `HiddenHollowCallWarpOut` | None | Nothing. The grotto's two map scripts create its contents (`HiddenHollowCreateEvents`) and move its hidden item's background event; a second trigger at (15,12) runs `System_Global_Passerby` |
| `clay_tunnel.s` `…WorkerRideToTunnel2` #4, `…3A` #5, `…3B` #6 | clay_tunnel npcs 16, 18, 17 (`WORKER_26`), each with its own hide flag | `CLAY_TUNNEL_2` 27,0,14; `CLAY_TUNNEL_3` 19,0,35 and 56,0,84 | Yes/No; sets its own hide flag and clears the far worker's | Moves the worker; 3 messages; arrivals `ClayTunnel2_Event_FadeIn` #2, `ClayTunnel3_Event_FadeIn` #7. The new game's setup sets the flags' first state, and the zone init map scripts of Driftveil City, Mistralton Cave and Twist Mountain 6 reset them to it (corrected by ticket 14) |
| `clay_tunnel_2.s` `ClayTunnel2_Npc_WorkerRide` #1; `clay_tunnel_3.s` `…WorkerRideA` #1, `…B` #2 | clay_tunnel_2 npc 7; clay_tunnel_3 npcs 8 and 13 | `CLAY_TUNNEL` 27,0,38; 16,0,7; 24,0,14 | same pattern | Arrival `ClayTunnel_Event_FadeIn` #7 |
| `clay_tunnel_3.s` `…WorkerRideC` #3 to `…F` #6 (missed by the first inventory, added by ticket 14) | clay_tunnel_3 npcs 9 and 12, the two ends of one ride, and 10 and 11, of another | No map change: `ActorDelete` and `ActorAdd` swap the workers and `ActorSetGPosition` moves the player to 26,73; 58,90; 26,48; 47,88 | same pattern | They join three caves of the zone that only carts reach (B's arrival, and two joined by warps 1 and 2) to each other and to the main cave |
| `relic_castle.s` `RelicCastle_Trigger_QuicksandA` #1, `…B` #2 | relic_castle triggers at (14,13) and (5,12), 5 by 5 | `MapChangeQuicksand RELIC_CASTLE_2` 15,11 and 10,10 | None | The command looks up the trigger under the player, so the trigger must exist |
| `plasma_frigate_3.s`, `_4.s`, `_6.s` `…Trigger_WarpPad` #1 | Triggers at (11,5), (7,14), (8,9) | `MapChangeWarpPad PLASMA_FRIGATE_10` or `_13` | The game's version picks which: `_10` on Black 2 (version 23), `_13` on White 2 | Nothing |
| `plasma_frigate_10.s` and `_13.s` `…WarpPad3` #4, `…4` #5, `…6` #6 | Triggers at (15,21), (26,10), (4,10) | `MapChangeWarpPad PLASMA_FRIGATE_3`, `_4`, `_6` | None | Nothing |
| `pokemon_league_2.s` `PokemonLeague2_Bg_Statue` #3 | pokemon_league_2 background event at (31,44) | `CallLeagueLiftWarp` | All four "beat the Elite Four member" flags, or a message | 1 message |
| `pokemon_league_5.s` to `_8.s` `…Trigger_WarpPad` #7 | A trigger in each room | `MapChangeWarpPad POKEMON_LEAGUE_2` 31,48 | Armed only after the member is beaten | Nothing |
| `driftveil_city_gym.s` `DriftveilCityGym_Bg_ElevatorSwitchToLift` #8 | driftveil_city_gym background event | `DRIFTVEIL_CITY_GYM_2` 8,0,4 | None | `DriftveilGymCallFreight 1`; 1 message; arrival `DriftveilCityGym2_Event_LiftArrive` #2 |
| `driftveil_city_gym_2.s` `DriftveilCityGym2_Bg_LiftSwitch` #1 | driftveil_city_gym_2 background event | `DRIFTVEIL_CITY_GYM` 12,0,87 | Reads a local work | `DriftveilLiftCallMove 1`; arrival `DriftveilCityGym_Event_FreightSetup` #2 |
| `castelia_city_gym.s` `…Event_ExitToGym2` #3; `castelia_city_gym_2.s` `…ExitToGym` #1, `…ExitToGymFade` #2 | No event: the gimmick, by number | Between the gym's two zones | A script parameter picks the spot | See the gyms below |
| `mistralton_city_gym.s` `MistraltonCityGym_Trigger_WindCannon` #5 | A trigger at (10,48), armed while the cannon's state is 0 | `MistraltonGymFireCannon 5` | Sets the state to 1 | Moves the guide, npc 5; 2 messages. Corrected by ticket 13: it fires no cannon for the player but blows the guide (actor 5) at the player, an intro. The gym's one cannon, at (11,8), is the gimmick's alone (`GymMistralton_CheckStep`) |
| `nimbasa_city_3.s` `NimbasaCity3_Trigger_WarpPad` #6; `nimbasa_city_8.s` `…WarpPad` #5 | A trigger at (11,8) in each | `MapChangeWarpPad` to `NIMBASA_CITY_5`, `_6` or `_7`; to `NIMBASA_CITY_10` or `_11` | `NIMBASA_CITY_SETUP_STATE` picks the room. Nimbasa City's zone init sets it to 0, and the lobby's zone init, finding 0, sets it by the weekday: Big Stadium's 1 leads to `_6`, 2 to `_7`, 3 to `_5`; Small Court's 5 to `_10`, 4 to `_11`. One work serves both lobbies (corrected by ticket 16) | Nothing. Each room's one warp leads back onto the lobby's pad (`nimbasa_city_3`'s warp 1, `nimbasa_city_8`'s warp 2, both at (11,8)) |
| `underground_ruins.s` `UndergroundRuins_Trigger_ChamberCutscene` #4 | underground_ruins trigger at (13,2), 5 by 1 | `UNDERGROUND_RUINS_2`, `_3`, `ROCK_PEAK_CHAMBER`, `ICEBERG_CHAMBER` or `IRON_CHAMBER` | The chamber key, the clock and two local works pick the room: `EVENT_WORK_LOCAL_01`, which the ruins' old switch (`UndergroundRuins_Bg_Switch`) sets only while the key is the Rock Peak key (0, the default), leads to the Rock Peak Chamber; else the Iron key (1) to the Iron Chamber, the Iceberg key (2) to the Iceberg Chamber, and with the Rock Peak key the hour, 0 to 11 to `_2` and 12 to 23 to `_3`. The result is `EVENT_WORK_LOCAL_00`, which the map scripts also show with the gimmick's model beside the door (`ShowRuinsModel`) (corrected by ticket 16) | The ruins' plugin (16) for the door's animation and model; an arrival script in each room |
| The five rooms' exit triggers (`underground_ruins_2.s` #1, `_3.s` #1, `iceberg_chamber.s` #2, `iron_chamber.s` #2, `rock_peak_chamber.s` #2) | A trigger at (14,60) in each | `UNDERGROUND_RUINS` 15,0,0 | None | Arrival `UndergroundRuins_Event_ChamberCutscene` #5 |
| `abyssal_ruins.s`, `_2.s`, `_3.s`, `_4.s` `…Trigger_Dive` #3 | A trigger on a rail in each | `CallDiving 1`, out to Undella Bay | None | Nothing |
| `abyssal_ruins_5.s` to `_8.s`, eight climbing triggers | Triggers at the stairs | Between `ABYSSAL_RUINS_5`, `_6`, `_7`, `_8` | Yes/No | 1 message; an arrival script on each side. The climb to `_8` also gives a medal (corrected by ticket 15) |
| `global_abyssal_ruins.s` `AbyssalRuins_Global_TorrentWater` #6 | No event: the engine, at the step limit | `CallDiving 2`, out to where the player last dived in, or to the spot an entrance's trigger set | Resets the wall puzzle's works | Global text. Corrected by ticket 15: it is one of five global scripts (#2 to #6, 10471 to 10475) that `event_abyssal_ruins.c` starts at the 0th, 100th, 300th, 450th and 500th step on floors 5 to 8, and at every step past 500. #2 says "Click!" and also resets the walls; #3 to #5 are warnings |
| `unity_tower_2.s` `UnityTower2_Npc_ElevatorAttendant` #1 | unity_tower_2 npc 0 (model 76) at (14,11) | `UNITY_TOWER_3` 10,0,5 | Yes/No; a floor select | Moves npc 0; a door prop; 4 messages; arrival `UnityTower3_Event_ElevatorArrive` #9 |
| `unity_tower_3.s` `UnityTower3_Bg_Exit` #8, `UnityTower3_Npc_Attendant` #10 | A background event at (10,6); npc 6 at (9,7) | `UNITY_TOWER_2` 14,0,5, or another floor | A list menu | Moves npc 6; arrivals `UnityTower2_Event_ElevatorArrive` #9 and the floor's own #9 |

## F and S: not kept

Activity rooms (F, 58 entries): the Battle Subway's challenges and agents, Black Tower and White Treehollow, the
Entree Forest and the Entralink, the Wireless Club's clerk, the Musical, Pokéstar Studios' filming, the World
Tournament, the Royal Unova, the champion's battle and the Hall of Fame, and Join Avenue's ceremonies.

Story warps (S, 43 entries): cutscenes and one-off scripted trips in Aspertia, Chargestone Cave, Driftveil, Floccesy,
Icirrus, the Giant Chasm, Lacunosa, Mistralton, Undella, Nacrene, Opelucid, the Plasma Frigate, the PWT, Routes 5, 6
and 21, Reversal Mountain, Striaton, Village Bridge and Virbank.

Three calls that could be overruled:

- **Clay's lift ride** after his battle is in S. The lift's own switch, in I, is the way in and out.
- **Skyla's first flight** to Lentimas is in S. The cargo service is the repeatable trip.
- **Route 21's gangplank** is in S. It sets the map replacement events that draw the frigate at Route 21. The frigate's
  boarding warps exist without it.

No caller was found for the scripts that enter Black Tower and White Treehollow; Black City has an ordinary warp
there.

## The Royal Unova, for reference

Boarding is `CasteliaCity11_Npc_AttendantRoyalUnova`: once a day, in the evening only, for 1,000 money. The cruise
ends by the engine's clock, which starts the boat's script 1, or by an NPC or a trigger on board. It is out of reach
by the spec.

## Strength boulders

65 boulder NPCs in 29 zones, all with `MOVE_CODE_NONE`, all running `FieldMove_Global_StrengthBoulder`, entry 1 of
`global_field_move.s`, a global script. 61 have no hide flag; four use Victory Road's two "hide boulder and Ace
Trainers" flags.

| Zone | Boulders (NPC ids) |
| --- | --- |
| clay_tunnel, _2, _3 | 2 (2, 3); 2 (3, 4); 2 (4, 5) |
| dragonspiral_tower_4, dreamyard, moor_of_icirrus, route_16 | 1 (0); 1 (1); 1 (1); 1 (1) |
| giant_chasm_2 | 4 (0 to 3) |
| guidance_chamber | 2 (0, 1) |
| mistralton_cave, _2 | 3 (0 to 2) each |
| relic_passage, _2, _3 | 1 (5); 2 (8, 9); 1 (4) |
| route_2, route_22 | 1 (0); 1 (12) |
| route_13, route_15, route_18 | 2 (0, 1) each |
| route_23 | 6 (10 to 15) |
| seaside_cave_2 | 7 (4 to 10) |
| twist_mountain_8 | 3 (0 to 2) |
| victory_road_4, _12, _14 | 1 (0) each |
| victory_road_17, _24 | 2 (0, 1) each |
| victory_road_20 | 4 (0 to 3) |
| white_treehollow_4 | 4 (0 to 3), reset by the engine on leaving |

## What each gym and dungeon needs

Black 2 has no Nacrene, Striaton or Icirrus gym zone. Icirrus's switches are in `icirrus_city_2`.

| Place | What the player must use |
| --- | --- |
| Castelia's gym | No events. The gimmick starts the current zone's entries by number. In the gym: 1 starts every ride, 2 ends a ride within the zone, 3 ends a ride that leaves (the map change), 4 and 5 end an arriving ride. In the second zone: 1 and 2 start a ride out. The second zone has no warp |
| Nimbasa's roller coaster (nimbasa_city_17) | Four switch triggers (entries 2 to 5, `RollerCoasterCallSwitch`). The gimmick starts 10 (a ride's start) and 11 (its end), named `Event_Unused1` and `Event_Unused2` though used, and 12, 6 and 7, the first stop of car 1 or 2: no ride, the car lowers, its trainer (one, picked by the player's x, added by 12) gets out and battles (7), and the car leaves empty. Three map scripts set it up, one from two "beaten" flags (corrected by ticket 11) |
| Driftveil's gym | The gym has no warp, so the two lift scripts above are the only way in and out. Inside: four elevator switches (background events, entries 4 to 7, `DriftveilGymCallElevator`). Seven triggers are forced trainer battles. Two map scripts set it up |
| Icirrus (icirrus_city_2) | Three switch triggers, which also move invisible `OBJ_CODE_0` objects standing in for the barriers, and eight ice-slide triggers (`IcirrusGymToggleMovementAtPlace`) that switch between walking and the slides' rails (corrected by ticket 13) |
| Opelucid's gym | Three sets of eight triggers that move a statue (`OpelucidGymCallMove 0` to `2`), a fourth set (`3`, with no battle: corrected by ticket 13), a button trigger, and a map script that resets the gimmick. A tier opens only once its Veterans' trainer flags are set and its button is pressed |
| Mistralton's gym | None needed: the trigger above is the guide's intro, and the cannon is the gimmick's (ticket 13) |
| Nimbasa's gym | None needed: the walkway is open ground, and the gimmick only draws (ticket 13) |
| Humilau's, Virbank's, Aspertia's gyms | None needed (inferred) |
| The Plasma Frigate | The warp pads above. The barriers are push-back triggers, so removing the triggers removes the block, and the switches and the password device are not needed. The barrier models may still be drawn (inferred). Checked by ticket 14: PLASMA_FRIGATE_10's three pads and its barrier row are one walkable area; the switches only change heights in the pipe maze south of it (`gimmick_plasma_frigate.c`). PLASMA_FRIGATE_3's two door warps share a tile, and its map scripts moved one away by `EVENT_FLAG_0x016c`; without them `GetWarpAtPosition` takes warp 0, to PLASMA_FRIGATE_11's deck |
| The Pokémon League | The statue lift and the room pads above. Each Elite Four room also has a second trigger that changes the room (`DisableRailLines`, `SetCamera` and a room event), inferred to be needed to walk further in. The champion's room has six entrance triggers. `PokemonLeague2_Event_LiftAnimation` exists and its caller was not found |
| Victory Road's badge gates | A map script and eight triggers check badges. Left as they are by the spec: the gates are drawn closed and can be walked through |
| The Abyssal Ruins | The dive and climbing triggers above. Corrected by ticket 15: floors 5, 6 and 7 each have a wall in front of their stairs up, and the walls are NPCs 0 and 1 (`System_Global_Passerby`). Floor 5's sign trigger moves its wall while the step count is 190 or less; floor 6's and 7's two wall-puzzle triggers are only signs, and their walls are moved by Flash and Strength used in front of them, which the engine turns into the global scripts #7 and #8 (`event_hm_event.c`). The walls went with the NPCs, so every floor's stairs can be reached with no puzzle |
| Relic Castle | The two quicksand triggers; its other rooms have none |
| Clay Tunnel | The ten cart workers (six at the ends of three rides between its zones, four at the ends of two rides inside Clay Tunnel 3; corrected by ticket 14), and boulders |
| The Underground Ruins | The chamber trigger and the five exits above |
| Strange House | None needed: the furniture is variant zones joined by warps |
| Chargestone Cave, Dragonspiral Tower, Celestial Tower, Twist Mountain, Seaside Cave, the Giant Chasm, Reversal Mountain | None needed beyond boulders |
