# 11: Castelia's gym rides and Nimbasa's roller coaster carry the player

**What to build:** The two gyms whose rides the engine drives can be crossed from the door to the far end and back,
with no trainer and no battle.

Both gimmicks find a ride in C, from where the player stands and walks, and then start scripts of the current zone
by number. With empty Gauntlet script files those numbers mean nothing, so the rides do not happen. Each zone's
Gauntlet script file gets Gauntlet scripts at exactly the numbers the engine starts:

- **Castelia's gym.** In the gym, entries 1 to 5: the start of every ride, the end of a ride within the zone, the
  end of a ride that leaves for the second zone, and the ends of the two rides that arrive. In the second zone,
  entries 1 and 2: the start of a ride back out. The second zone has no warp, so the rides are its only way in and
  out.
- **Nimbasa's roller coaster.** Entries 10 and 11 start and end a ride. Entries 12, 6 and 7 are the first ride of
  two of the cars, which vanilla plays whenever the zone is entered fresh, with two trainers added and two battles.
  Gauntlet's play the ride alone. The four track switches are triggers, entries 2 to 5 in vanilla, and are kept as
  Gauntlet triggers. Vanilla's map scripts set the coaster up from two "beaten" flags; a Gauntlet map script sets the
  state a fresh visit needs and nothing else.

Ticket 01's check means a number this ticket misses runs nothing instead of garbage. `travel-inventory.md` says what
each numbered entry does.

**Blocked by:** 01, 07.

**Status:** resolved

- [x] Each Gauntlet script file has a Gauntlet script at every number its gimmick starts, and a comment at the top
      of the file says which numbers are fixed and why.
- [x] In Castelia's gym every ride carries the player, including the rides into the second zone and back.
- [x] In Nimbasa's roller coaster zone every car can be boarded and ridden to its stop, and the four switches change
      the track.
- [x] No NPC appears and no battle starts in either gym.
- [x] Leaving and entering either gym again leaves the rides working.
- [x] Every script and message is Gauntlet's, and the stage check passes.
- [x] The reachability tool no longer lists Castelia's second gym zone.
- [x] The branch builds.

**For the user to confirm in the emulator:**

- [x] Cross Castelia's gym to its last room and come back to the door.
- [x] Ride Nimbasa's roller coaster to the far platform and come back.

## Comments

**The numbers, from the C.** `gimmick_gym_insect.c`: `GymInsect_RideEvent` starts entry 1 when a ride starts and
`ride->entry->script + 2` when it ends. `sRides` gives `script` 0 or 1, so that is 2 for a ride within the gym and 3
for rides 8 and 14, which leave for `ZONE_CASTELIA_CITY_GYM_2`. In the second zone, `GymInsect_RideEventZone488`
starts `script + 1` (entry 1 for ride 9, entry 2 for ride 15), whose script changes the map to the gym. The ride
event keeps running across that map change and ends with `script + 4` of the zone it is in by then, the gym: entry 4
after ride 9 and 5 after ride 15. `gimmick_roller_coaster.c` names its five numbers: `SCRIPT_RIDE_START` 10,
`SCRIPT_RIDE_END` 11, `SCRIPT_INTRO_START` 12, `SCRIPT_INTRO_RIDE` 6, `SCRIPT_INTRO_END` 7. These are the numbers the
ticket and `travel-inventory.md` give. Ticket 06 of `.scratch/blank-canvas/` lists no other numbered start in these
zones.

**What was built.** `gauntlet_castelia_city_gym.s` has five entries: the start of every ride (the cocoon's effect and
the step in), the end of a ride within the gym (the step off, by the end parameter in 0x8001), the end of a ride to
the second zone (`MapChangeCore ZONE_CASTELIA_CITY_GYM_2` to 15, -1, 20 after ride 14 and to 9, -1, 13 after ride 8,
then a fade in and a jump), and the ends of the two rides back (to the ground floor and to the upper floor).
`gauntlet_castelia_city_gym_2.s` has two: the step into the ride, a fade out and `MapChangeCore ZONE_CASTELIA_CITY_GYM`
to vanilla's 4, 20, 13 or 8, 0, 4. These ports keep vanilla's movements, sounds, coordinates and pairings of
direction to jump, and drop vanilla's temporary works. One pairing looks odd: in the second zone, facing 0 does a
1-tile left jump, and 2 and 3 do 2-tile up and down jumps. Vanilla's map change positions also look swapped (ride 9
lands at 8, 0, 4 but its script changes the map to 4, 20, 13). The ride's curve, not the map change, puts the player
where the ride lands, so both are kept as vanilla has them. These rides are not trips: they reserve nothing, because
the gimmick itself starts the end script in the next zone.

`gauntlet_nimbasa_city_17.s` has twelve entries, with 6, 7, 10, 11 and 12 at their fixed numbers. 10 and 11 are the
ride's boarding and getting off (jump in, jump out). Vanilla names these two `NimbasaCity17_Event_Unused1` and
`_Unused2`, but they are used. Entries 2 to 5 are the four switch triggers (`RollerCoasterCallSwitch 0` to `3`), with
one Gauntlet message, "The track has switched!". The four triggers are in the events at vanilla's tiles, variables
and values. Entry 1 is the ON_ZONE_INIT map script and entry 8 the ON_ZONE_NEW_LOAD one. Entry 9 is a spacer that
nothing starts. The map scripts are both in the events' `init_scripts` (which the engine reads) and in
`init_gauntlet_nimbasa_city_17.s`. A comment at the top of each of the three files says which numbers are fixed and
why.

**Correction to the ticket and the inventory: a car's "first ride" is not a ride.** `RollerCoaster_IntroEvent` never
hides the player or loads a ride curve. Cars 1 and 2 lower at the platform, script 6 runs (vanilla: the player steps
back and the trainer jumps out of the car), and then the car leaves empty while script 7 replaces the event (vanilla:
the battle and `RollerCoasterSetCarIntroSeen`). Script 12 adds one trainer, chosen by the player's x, not two.
`GimmickState_SetID` clears the coaster's state when the zone is entered from one with another gimmick, and vanilla's
`NimbasaCity17_Init_Setup` marks a car's stop as seen only once its trainer is beaten. Played "alone", that stop would
make the first face-up at car 1 or 2 lower an empty car and send it off without the player. So Gauntlet's map script
(entry 1) marks both stops as seen (`GimmickSetNimbasaFlags` with 1 and 1) on every load, and every car can be boarded
at once. That is all it does: it reads no flag. Entries 12 and 6 do nothing, and 7 marks both stops as seen, so that
nothing breaks if anything ever starts them. The NEW_LOAD script (entry 8) is vanilla's: it restarts the coaster's
sound when a saved game is continued in the zone. Vanilla's RELOAD script, which placed the two trainers, is dropped.

**Castelia's shortcut stays shut.** Vanilla's gym script 4 (the end of the ride back to the ground floor) opened the
cocoon at 8, 0, 4 the first time and set `EVENT_FLAG_CASTELIA_CITY_GYM_FOUND_INSECT_OBJECT` (0x109). That opens ride
8, a shortcut from the ground floor into the second zone (`RIDE_OBJECT_0`). Gauntlet's script 4 does the landing only,
so the gym's state doesn't change with a ride. The second zone stays reachable by ride 14 from the upper floor, and
both rides out of it are open.

**A new rule of the stage check.** `STARTED_BY_NUMBER` in `tools/gauntlet/stage_check.py` lists the three zones with
the numbers their gimmick starts. A zone whose Gauntlet script file has no entry at one of them fails with "script the
engine starts missing", which names the number and what it is for. Before this ticket's scripts were written, the
check listed exactly the 12 missing numbers. Four tests cover the rule, one of which pins the table. A later ticket
that keeps another gimmick that starts scripts by number adds its zone there. `docs/stages.md` and `docs/scripts.md`
describe the rule and the fixed numbers.

**Checked by tools.** The build passes with no C changed. The stage check passes. All 74 Gauntlet tool tests pass,
including the four that need the ROM. `build/include/generated/constants/script_ids.h` puts every entry at its number
(the gym 1 to 5, the second zone 1 and 2, the coaster 6, 7, 10, 11 and 12, and the switches 2 to 5). The built
binaries hold the four map changes byte for byte (`MapChangeCore` 488, 9, 65535, 13, 0 and 488, 15, 65535, 20, 0 in
the gym's; 29, 4, 20, 13, 1 and 29, 8, 0, 4, 2 in the second zone's). The built map script table of
`init_gauntlet_nimbasa_city_17` points type 2 at entry 1 and type 3 at entry 8. The events census lists the coaster
zone's four triggers and two map scripts under their Gauntlet labels, and no NPC in any of the three zones. The
message's `#define` exists. Not seen: the rides, the switches' animation and the coaster's sound, which only the
emulator shows. The boxes for the rides, the switches and re-entering are left for the emulator.

**Reachability.** Ticket 06's tool landed on `gauntlet` before I merged it. Ticket 06 listed
`ZONE_CASTELIA_CITY_GYM_2` as out of reach. After the merge, the full check doesn't list it (28 zones out of reach in 13
places, none of them this ticket's, 0 map changes not read). `--why ZONE_CASTELIA_CITY_GYM_2` reaches it by the gym's
`MapChangeCore` (`gauntlet_castelia_city_gym.s:72`), also with `--from ZONE_CASTELIA_CITY_GYM --no-fly`.
`ZONE_NIMBASA_CITY_17` is reached by its warp.

**2026-12-01, user.** Confirmed in the emulator: every check above holds.
