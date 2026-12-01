# 16: The Underground Ruins' chambers and Nimbasa's stadium rooms are reachable

**What to build:** Three doorways where vanilla picked the room for the player lead to every one of their rooms. The
user chose a fixed order: each use of the doorway leads to the next room, and after the last to the first again.

- **The Underground Ruins.** One trigger leads to one of five rooms, which vanilla picks by a chamber key and the
  clock. Each room has a trigger that leads back. Vanilla plays the ruins' own animation on the way in and out,
  through a script plugin, and each room has an arrival script.
- **Nimbasa's two stadiums.** A warp pad in each lobby leads to one of three rooms in one stadium and one of two in
  the other, which vanilla picks by a daily state. The rooms are joined to their lobby by ordinary warps on the way
  back.

Where the doorway's next room is remembered is decided here. It must survive leaving the zone, so a zone's local
variables, which reset, are not enough, and it must not be a variable that anything still in play reads.

`travel-inventory.md` has the vanilla scripts, the events and the targets.

**Blocked by:** 07.

**Status:** resolved

- [x] Using the Underground Ruins' doorway five times in a row, coming back each time, visits each of the five
      rooms once, in the same order every time, and the sixth use leads to the first room again.
- [x] Each of the five rooms leads back to the ruins, in control on arrival.
- [x] Each of Nimbasa's two stadium pads leads to each of its rooms in turn, in a fixed order, and every room leads
      back to its lobby.
- [x] The order survives leaving the place and saving and continuing.
- [x] Which variable remembers each doorway's next room, and why it is safe to use, is written in this ticket's
      comments.
- [x] Every script and message is Gauntlet's, and the stage check passes.
- [x] The reachability tool no longer lists any of the five rooms or the five stadium rooms.
- [x] The branch builds.

**For the user to confirm in the emulator:**

- [x] Use one stadium's pad until it comes back to the first room, returning to the lobby each time.

## Comments

### 2026-12-01, the implementer of ticket 16

**Where each doorway's next room is remembered.** Each doorway has a work of its own, one that nothing in the game
read or wrote before, renamed in `generated/vars.txt` so that the scripts say what it is and a later search finds it
taken:

| Doorway | Work | Values, in order |
| --- | --- | --- |
| The Underground Ruins' door | `EVENT_WORK_GAUNTLET_UNDERGROUND_RUINS_NEXT_CHAMBER` (0x4050) | 0 `UNDERGROUND_RUINS_2`, 1 `_3`, 2 `ROCK_PEAK_CHAMBER`, 3 `ICEBERG_CHAMBER`, 4 `IRON_CHAMBER` |
| Big Stadium's pad (`nimbasa_city_3`) | `EVENT_WORK_GAUNTLET_BIG_STADIUM_NEXT_ROOM` (0x4051) | 0 `NIMBASA_CITY_5`, 1 `_6`, 2 `_7` |
| Small Court's pad (`nimbasa_city_8`) | `EVENT_WORK_GAUNTLET_SMALL_COURT_NEXT_ROOM` (0x4052) | 0 `NIMBASA_CITY_10`, 1 `_11` |

Why they are safe:

- **They survive.** Works from 0x4020 are in the saved event work block (`EventWork`, 431 works from 0x4000), and a
  map change clears only 0x4000 to 0x401E (`FieldScript_ResetMapLocalEvents` calls `EventWork_WorkResetRange(...,
  0x4000, 0x401f)`, whose end is exclusive). Nothing else clears a range of works. A new game zeroes the block
  (`EventWork_Init`), so the first use leads to the first room.
- **Nothing else reads or writes them.** I listed every work against every reference in the tree, by name and by
  number (hex and decimal): every script file (Gauntlet, global and vanilla), every events file and other data in
  `res/`, and all of `src/`, `include/` and `lib/`. These three had none. The code reaches some works by an index
  rather than a name, so I read every `EventWork_GetWorkPtr` call: the actors' graphics works 0x4020 to 0x402F
  (`actor.c`), the follower's 0x4043, the Memory Link's 0x4045 to 0x404C (`save_data_memory_link.c` and the Pokémon
  Center's script command), the Monolith's 0x404D, the map replacements' 0x4031 to 0x403A, the badge gates' 0x40E4 to
  0x40EC, the shop's and the multiboot's local works, and the works that events and map script conditions name. None
  reaches 0x4050 to 0x4052. The block is 0x404E to 0x406F, 34 works with no reference at all, so the three sit inside
  a run that the game never touched.
- **Why not vanilla's own.** The ruins chose by `EVENT_WORK_LOCAL_00` and `_01`, which a map change clears.
  `EVENT_WORK_NIMBASA_CITY_SETUP_STATE` is read only by vanilla scripts now out of play, so it would have been safe,
  but it is one work for both lobbies (1 to 3 for Big Stadium, 4 and 5 for Small Court), and two independent counters
  need two works. Using three unused works keeps all three alike and leaves the vanilla work as vanilla had it.

Each script tests the work, sets it to the next value, then changes the map, so saving in a room keeps the order.
A value outside the order (none can occur) leads to the first room.

**What was built.**

- `gauntlet_underground_ruins.s`: `GauntletUndergroundRuins_Trigger_Doorway` (entry 1) on vanilla's trigger at
  (13,2), 5 by 1, which fires with no work test as vanilla's did. It keeps vanilla's door: the step to the door's middle
  from x 13, 14, 16 or 17, the camera on the door, the door's animation (`SetRuinsAnimFrame 0`, `PlayRuinsAnim 1`)
  and sound, the walk in and the fade. It then reserves the chamber's arrival and changes the map to vanilla's 15, 0,
  61 facing up. `_Event_ArriveFromChamber` (2) is vanilla's `UndergroundRuins_Event_ChamberCutscene`: the door open,
  the walk out, the door closing and the camera back. `_Init_ShowNextChamber` (3), a map script on new load and on
  reload as vanilla's two were (`init_gauntlet_underground_ruins.s` and the events' `init_scripts`), shows the
  gimmick's model beside the door for the chamber it leads to next (`ShowRuinsModel`: 0 Rock Peak, 1 Iceberg, 2 Iron,
  3 for the Underground Ruins 2 and 3), as vanilla's showed the one it picked. Plugin 16 is loaded by zone 565, the
  ruins, so its commands work in the Gauntlet file.
- The five chambers' files (`gauntlet_underground_ruins_2.s`, `_3.s`, `gauntlet_rock_peak_chamber.s`,
  `gauntlet_iceberg_chamber.s`, `gauntlet_iron_chamber.s`): `_Trigger_ExitToRuins` (entry 1) on vanilla's trigger at
  (14,60), 3 by 1: the step down, the fade, the ruins' arrival reserved, the map change to vanilla's 15, 0, 0 facing
  down. `_Event_ArriveFromRuins` (2): the fade in and vanilla's two steps up, then `ActorsUnpauseAll`, so the player is
  in control. The five vanilla files were the same script, and so are these.
- `gauntlet_nimbasa_city_3.s` and `_8.s`: `_Trigger_WarpPad` (entry 1) on vanilla's trigger at (11,8). Each is a
  `MapChangeWarpPad` to vanilla's tile in each room (`_5` 9,29; `_6` 9,61; `_7` 10,29; `_10` and `_11` 6,25), which
  spins out and in by itself and needs no arrival. Each room's one warp, kept since ticket 04, leads back onto the
  lobby's pad.

**Dropped.** The ruins' old switch (`UndergroundRuins_Bg_Switch`), its chamber key test and its messages; the
psychic; the chambers' signs, inscriptions and legendary battles; the lobbies' daily setup (the sport by weekday, the
crowds, the stadium trainers' table) and their receptionists and policemen; the rooms' own map scripts, which set up
trainers and crowds. The chambers' vanilla map scripts were bare `VMHalt`s.

**The inventory, corrected.** Its two rows were right in outline. I added what picks the room: in the ruins, the
switch works only with the Rock Peak key (0, the default) and leads to the Rock Peak Chamber, the Iron and Iceberg keys
lead to theirs, and otherwise the hour picks `_2` (0 to 11) or `_3` (12 to 23); the result is also shown by the
gimmick's model. In Nimbasa, one work serves both lobbies, reset by Nimbasa City's zone init and set by the weekday in
the lobby's (Big Stadium 1 `_6`, 2 `_7`, 3 `_5`; Small Court 5 `_10`, 4 `_11`), and the rooms' warps lead back onto
the pad.

**Checked.**

- The reachability tool lists none of the ten rooms (13 zones left, all other tickets'). `--why` reaches each room
  through its doorway's map change, and `--from <room> --no-fly --why` reaches the ruins or the lobby from each one.
- Read back from the built scripts: the door sets its work to 1, 2, 3, 4, 0 in the branches that lead to `_2`, `_3`,
  Rock Peak, Iceberg and Iron, each reserving entry 2 (the chamber's arrival) before its `MapChangeCore`; each chamber
  reserves entry 2 of the ruins before its map change; Big Stadium's pad sets 1, 2, 0 for `_5`, `_6`, `_7`, and Small
  Court's 1, 0 for `_10`, `_11`. The built events archive shows the seven triggers and the ruins' two map scripts
  under their Gauntlet labels.
- The stage check passes (615 zones, 1 stage), 95 Gauntlet tool tests pass, and the ROM builds with no warning.

**For the emulator.** The door's animation, the model beside the door changing after each trip, and the warp pads'
spin are only visible there.

**2026-12-01, user.** Confirmed in the emulator: every check above holds.
