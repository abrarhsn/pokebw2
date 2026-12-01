# 09: The Anville train runs, and Gear Station can be left

**What to build:** Gear Station is a place the player can walk into, take a train from, and walk out of again.

- **The way out.** Nimbasa City's door leads into the station, and vanilla's way back is a trigger script, because
  the station's own warp has no destination. Without it the station is a trap: Fly and the Escape Rope are both off
  inside. Gauntlet's trigger does what vanilla's did, with nothing story attached: it walks the player out and
  arrives in Nimbasa City, where a Gauntlet script finishes the arrival.
- **The Anville train.** The depot agent on the station's Anville platform takes the player to Anville Town, and
  Anville's agent brings them back. Vanilla's script for this is a global one that speaks vanilla lines, so both
  ends are written again in their zones' Gauntlet files, in the pattern ticket 07 set. The train's own animation is
  kept; it uses the Battle Subway's script plugin.

The Battle Subway's trains, challenges and agents are not part of this: its cars are activity rooms and stay out of
reach.

`travel-inventory.md` has the vanilla scripts, the events and the targets.

**Blocked by:** 07.

**Status:** resolved

- [x] Walking to Gear Station's exit takes the player back to Nimbasa City, in control, on a new save.
- [x] The Anville platform's agent asks one question in Gauntlet's words and takes the player to Anville Town.
- [x] Anville Town's agent brings the player back to the platform.
- [x] Each arrival fades in with the player in control, and the train's animation plays where vanilla plays it.
- [x] No Battle Subway agent, challenge or car is reachable.
- [x] Every script and message is Gauntlet's, and the stage check passes.
- [x] The reachability tool no longer lists Anville Town, and Gear Station's zones lead back to Nimbasa City.
- [x] The branch builds.

**For the user to confirm in the emulator:**

- [x] Gear Station can be entered from Nimbasa City and left again.
- [x] The train runs to Anville Town and back.

## Comments

### 2026-12-01, the implementer of ticket 09

**What was built.** Four zones' Gauntlet files, following ticket 07's pattern for a trip:

- `gauntlet_gear_station_9.s`, the Anville platform: `GauntletGearStation9_Init_Train` (entry 1, both map scripts),
  `_Npc_AnvilleTrain` (2, the depot agent), `_Trigger_AnvilleTrain` (3, the trigger in front of the agent) and
  `_Event_ArriveByTrain` (4). The agent is vanilla's NPC (id 0, `OBJ_CODE_DEPOT_AGENT`, at 12, 15 facing left), and the
  trigger is vanilla's 1 by 4 strip at x 12, z 14 to 17, both running Gauntlet's scripts now. Both ask "Would you like to
  take the train to Anville Town?" (`GauntletGearStation9_Text_TrainToAnville`). The trigger first turns the player and
  the agent toward each other, as vanilla's did. Yes walks the player and the agent onto the train from the side the
  player stands on, plays the train's departure (`Tool 19, 3` and two sounds), fades out, reserves Anville Town's
  arrival and changes the map to vanilla's 22, 0, 54 facing 2. No leaves the player where they are, or steps them one
  tile left off the trigger, as vanilla's did.
- `gauntlet_anville_town.s`: `GauntletAnvilleTown_Event_ArriveByTrain` (entry 1: fade in, place name, control back)
  and `_Npc_TrainToGearStation` (2), vanilla's depot agent (id 2 at 22, 52 facing left), asking "Would you like to take
  the train to Nimbasa City?" (`GauntletAnvilleTown_Text_TrainToNimbasa`). Yes walks the player to the train's door,
  fades out with vanilla's sound, reserves the platform's arrival and changes the map to vanilla's 16, 0, 14 facing 1.
- The platform's arrival is vanilla's `GearStationAgent_Global_ReturnFromSubway` written again: the player is put in
  the train's door (16, 0, 13), the agent turns, the screen fades in, and the player walks off the train to the left of
  the agent. Like vanilla's, it shows no place name.
- `gauntlet_gear_station.s`, the concourse: `GauntletGearStation_Trigger_WarpToNimbasa` (entry 2), vanilla's rail
  trigger at the entrance (component 2, front 0, side -4), which puts the player on the exit's rail, walks them out,
  reserves Nimbasa City's arrival and warps to Nimbasa City at 422, 459 facing 1, with the lens flare, as vanilla's did.
  `gauntlet_nimbasa_city.s`'s `GauntletNimbasaCity_Event_ArriveFromGearStation` (entry 2) shows the place name and
  steps the player down off the door, as vanilla's `NimbasaCity_Event_PlaceName` did.

No script tests or sets a story flag, a price or the clock. Vanilla's second line after the answer ("Please board",
"This is a quiet town!") is gone, and so is the daily train index that the platform's departure set
(`AnvilleTrainGetDailyIndex EVENT_WORK_0x4162`), whose only readers were Anville Town's vanilla scripts.

**The way in, which the ticket didn't name: a decision taken from vanilla's data.** Nimbasa City's door arrives at
the station's ninth warp, on a rail of its own (component 5). Vanilla then walked the player ten steps left and put
them on the concourse's rail (`PlayerSetRailPosition 2, 0, 1`) in `GearStation_Init_PlaceName`, a map script that ran
on a condition: `EVENT_WORK_GEAR_STATION_PLACE_NAME_STATE` is 1, which Nimbasa City's zone init set. With both map
scripts gone since ticket 04, a player entering the station would be left on the arrival's rail. I didn't trace whether
that rail joins the concourse, but vanilla moves the player off it by script, so I assumed it doesn't. Fly and the
Escape Rope are off inside, so that would be a trap. So Gauntlet keeps both halves, each doing only that:
`GauntletNimbasaCity_Init_GearStationWalkIn` (Nimbasa City's zone init) sets the work, and
`GauntletGearStation_Init_WalkIn` (the station's map script condition on it) walks the player in, shows the place
name and resets the work. The work is set only in Nimbasa City, so coming back from a platform plays no walk-in. This
is the spec's rule for a kept mechanism whose state a map script set when the zone loaded.

**The train's animation: kept, with the platform's map scripts.** The train is a field effect of the Battle Subway
gimmick, which `gear_station_9` has. Vanilla's two map scripts started it (`Tool 34`, by
`GearStationAgent_Global_ToolHelper`), and the departure's `Tool 19` animates it. The gimmick allocates the effect's
slot zeroed, so without the map scripts `Tool 19` would be given no effect, and probably crash. Gauntlet's
`GauntletGearStation9_Init_Train` does `Tool 34` on `MAP_SCRIPT_ON_ZONE_RELOAD` and `_NEW_LOAD`, as vanilla's did, in
both the map script file and the events' `init_scripts`. `Tool` is plugin 1's command, which zones 66 to 76 load, the
station's included (zone 74). Anville Town (418) loads no plugin, so its scripts use none.

**What Anville Town's platform draws: not decided, for the emulator.** Vanilla's Anville map scripts hid the train
model at the platform while `EVENT_WORK_0x4162` was 0, as on a new save, and otherwise swapped in that day's train
(`BMSetVisible` / `BMChangeMdlID 8, 24, 25`). They are out of play, so the platform now shows whatever the map places
there by default, which I couldn't read from the data. If the user wants it hidden, or a particular train, a Gauntlet
map script can do that.

**Out of reach and left alone.** The Battle Subway's cars (`ZONE_BATTLE_SUBWAY`, `_2`) are on the out-of-reach list,
and the reachability check reaches neither. Only the subway's scripts led there, and none are left. The station's
other agents and the subway's challenge desks have been gone since ticket 04. The seven Battle Subway platforms
(`gear_station_2` to `_8`) stay walkable lobbies by their warps. Their vanilla map scripts, which drew the trains and
ran the challenge's states, are out of play, so no train is drawn there now. That changes what is drawn, not where the
player can walk.

**Checked by tools.** The stage check passes, and it went red on the platform's departure until Anville Town's arrival
existed. The events census of the built archive shows each event under its Gauntlet label: the platform's NPC id 0 at
12, 15, its trigger at 12, 14 and both map scripts; Anville's NPC id 2 at 22, 52; the concourse's rail trigger and its
condition; Nimbasa City's zone init. The built binaries, read back: the platform has `RTReserveScript 1` and
`MapChangeCore` ZONE_ANVILLE_TOWN, 22, 0, 54, 2; Anville has `RTReserveScript 4` and `MapChangeCore`
ZONE_GEAR_STATION_9, 16, 0, 14, 1; the concourse has `RTReserveScript 2` and `MapChangeWarp` ZONE_NIMBASA_CITY, 422,
459, 1. Those are the arrivals' entry numbers. The concourse's map script condition is work 0x417c, value 1,
script 1, and the platform's first entry is `Tool 34`. The reachability check (ticket 06, merged in) no longer lists
Anville Town or any Gear Station zone. It reaches Anville Town without Fly, by the train
(`--no-fly --why ZONE_ANVILLE_TOWN`). From Gear Station it reaches Nimbasa City by the exit's map change, and from
Anville Town it reaches the platform and Nimbasa City. The branch builds with no compiler warnings after merging tickets 06 and 05, and the 91 Gauntlet tool tests pass. Not
seen: anything on screen. The walk-in, the trains' animations, the fades and what Anville's platform draws are the
user's emulator boxes.

### 2026-12-01, the code review's fixes

**The walk-in is needed: the arrival's rail does not join the concourse, traced from the station's rail data.** The
review asked for the assumption above to be traced. Gear Station has rail ID 4 (`ZONE_RAIL_ASSIGNMENTS`,
`system/zone/zone_data.c`), whose header names rail file 2 (`res/field/rails/headers.json`, `002.json`). A rail
position's component is a line of that file (`FieldRailSystem_NormalizePosition`), and the player moves from one line
to another only at a point both lines meet at. The file has two parts that share no point:

- The concourse: lines 0 to 3 (`RE_LINE_1` to `RE_LINE_4`, 16 tiles long, 9 across), a loop through points 0 to 3
  (`POINT_START`, `POINT_01`, `POINT_02`, `POINT_03`). The platforms' warps (components 0 to 3) and the exit's trigger
  (component 2, front 0) are on it.
- The way in: line 5 (`div_6_RE_LINE_STAIRS`, 3 tiles) from `POINT_ENTRANCE` to point 6, line 4 (`RE_LINE_STAIRS`, 6
  tiles) to point 5 (`POINT_setsuzoku`), and line 6 (`RE_LINE_6`, 2 tiles) to point 7 (`RE_POINT_7`). Nimbasa City's
  door arrives at warp 8, on component 5, line 5. Every tile of the three lines is walkable (no collision flag, bit 16
  of the tile type), but point 7 meets line 6 alone, so the way in is a dead end. Point 7 is at z 1867776, two tiles
  from `POINT_START` at z 1736704, with no line between them.

Vanilla's map script walked the player ten steps along the way in, of its eleven tiles, and then put them on the
concourse with `PlayerSetRailPosition 2, 0, 1`, line 2 at `POINT_START`'s end: the jump across those two tiles. Without
it the player would be stuck on the way in, so `GauntletGearStation_Init_WalkIn` and
`GauntletNimbasaCity_Init_GearStationWalkIn` stay.

**2026-12-01, user.** Confirmed in the emulator: every check above holds.
