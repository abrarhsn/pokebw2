# 07: The ferry between Virbank and Castelia runs

**What to build:** The player can sail from Virbank City to Castelia City and back, from the first minute of a new
game. This is the only link between the starting corner and the rest of Unova, and the first way of travelling that
Gauntlet writes, so it sets the pattern the other travel tickets copy.

An attendant stands at each pier, where vanilla's stood. Talking to one asks a single neutral yes or no question.
Yes plays the vanilla boarding animation where vanilla has one, changes the map, and a script of the arriving zone
fades the screen back in. No does nothing. There is no story flag, no price, no time of day, and no vanilla line.

Both scripts of each direction are entries of their zones' Gauntlet script files, with messages of their Gauntlet
text banks, and the departure reserves the arrival by its Gauntlet number. Vanilla's Virbank attendant is hidden by a
flag until the story clears it; Gauntlet's is always there. Vanilla's departure from Virbank also sets the map
replacement that draws the ship at Castelia's pier. Whether Gauntlet's does is decided here from what the pier looks
like without it, and raised with the user if it is not obvious.

`travel-inventory.md` has the vanilla scripts, the NPCs' places and the targets.

**Blocked by:** 04.

**Status:** resolved

- [x] An attendant stands at Virbank's pier and at Castelia's on a new save.
- [x] Each asks one yes or no question in Gauntlet's words, and No leaves the player where they are.
- [x] Yes takes the player to the other pier, with the vanilla boarding animation where vanilla has one, and the
      screen fades back in on arrival with the player in control.
- [x] No flag, variable, item or money is tested or changed, except what drawing the ship needs, if that is kept.
- [x] The four scripts and their messages are Gauntlet's, and the stage check passes.
- [x] What was decided about the ship at Castelia's pier is written in this ticket's comments.
- [x] The scripts document shows the pattern for a trip: the question, the departure, the reserved arrival.
- [x] The branch builds.

**For the user to confirm in the emulator:**

- [x] The ferry runs from Virbank to Castelia and back.
- [x] Refusing does nothing, and nobody else is at either pier.

## Comments

### 2026-12-01, the implementer of ticket 07

**What was built.** `gauntlet_virbank_city_5.s` and `gauntlet_castelia_city_10.s` each have two entries: the
attendant's departure (`Gauntlet<Zone>_Npc_FerryAttendant`, entry 1) and the arrival from the other pier
(`Gauntlet<Zone>_Event_ArriveByFerry`, entry 2). Each departure reserves the other zone's arrival by its label. Their
two messages, `GauntletVirbankCity5_Text_SailToCastelia` and `GauntletCasteliaCity10_Text_SailToVirbank`, read "Would
you like to sail to Castelia City?" and "... Virbank City?". Yes closes the window, fades out and changes the map to
vanilla's tile and facing (Castelia 12, 0, 10 facing 2; Virbank 6, 0, 5 facing 1). Virbank's departure also fades the
music and plays vanilla's 3D ship scene, `Call3DDemo 26`, between `FieldClose` and `FieldOpen`; vanilla's Castelia
departure has no scene, so neither does Gauntlet's. No ends the script where the player stands. Both arrivals fade in
and show the place name, as vanilla's do. The attendants are NPCs of the two events files at vanilla's tiles, facings,
ids (Virbank 2, Castelia 0) and model (`OBJ_CODE_359`), with `"flag": 0`: Virbank's is no longer hidden by
`EVENT_FLAG_VIRBANK_CITY_5_HIDE_FERRY_ATTENDANT`. Neither script reads or sets any flag, variable, item or money.

**The ship at Castelia's pier: not drawn, decided from the data.** Vanilla's ordinary departure,
`VirbankCity5_Npc_FerryAttendant`, does not set map replacement event 3. Only the story's first crossing with the
rival does (`VirbankCity5_Npc_RivalFerry`, `MapReplaceSetEvent 3, 1, 1`), and `pwt_2.s` clears it later in the
story. So vanilla's repeat ferry trips after that point arrive at a pier with no ship, which `travel-inventory.md`
had wrong. The event swaps one map model of `MAP_MATRIX_CASTELIA_CITY_10`, `CASTELIA_CITY_10_C03_J00_00` for
`SHIP_J00_00` (`res/field/matrices/replacements.json`, condition 6, work 0x4034). The two models' `terrain_0.csv` are
identical in all 1,024 cells, so the ship only changes what is drawn: the arrival tile and the attendant's tile are
walkable either way. Gauntlet's departure leaves the event alone, and the pier looks as it does on vanilla's later
trips.

**Checked by tools.** The build passes (no C changed). The stage check passes. The events census of the built archive
lists one NPC in each of the two zones, the attendant, under its Gauntlet label (`npcs[0] id 2 at x 6, z 3` and
`npcs[0] id 0 at x 11, z 10`). The built script binaries, read back: Virbank's departure has `RTReserveScript 2` and
`MapChangeCore 38` (ZONE_CASTELIA_CITY_10), 12, 0, 10, 2, and `Call3DDemo 26, 0`. Castelia's has `RTReserveScript 2`
and `MapChangeCore 452` (ZONE_VIRBANK_CITY_5), 6, 0, 5, 1. Entry 2 of each file is its arrival. The messages are
message 0 of each Gauntlet bank. All 70 Gauntlet tool tests pass. Not seen: the trip itself, the ship scene and the
fade in, which are the user's emulator boxes.

**A new rule of the stage check, for the travel tickets.** A misspelled label in `SCRIPT_ID(...)`, or any other name
the assembler doesn't know, assembles to 0 without a warning, and no packer catches it. I checked this with a
one-line script. The script packer reads binaries, and the events packer resolves only the events' labels. So the
stage check now reads every Gauntlet script file's `RTReserveScript` lines and reports, under the new reason "reserved
script missing", a reserve that names a script by number, one that no `MapChange*` to a `ZONE_` follows before the
script's `VMHalt`, and one whose label is no entry of the Gauntlet script file of the zone that the map change leads
to. A misspelled zone fails too, since its file doesn't exist. Four tests in `test_stage_check.py` cover it.
Departures by commands with no zone argument (`ElevatorChangeMap`, `CallDiving`, the warp-pad and lift commands that
look the target up) are reported as having no map change if they reserve a script. The ticket that first writes one
should widen `MAP_CHANGE` in `stage_check.py` or check its target by hand.

**Docs.** `docs/scripts.md` has the trip pattern (the event, the question, the departure, the reserved arrival) with
the ferry as its example, and the new rule. It also corrects one line: `VMJumpIf CMP_STACK` jumps when the comparison
is FALSE (`ScriptCommand_Vm_VMJumpIf` jumps when the popped value is not 1), as `constants/field_script.h` already
said. The document had it the other way round. That line is shared with `main`, where it is also wrong.
`docs/stages.md`'s description of the stage check names the new rule.

**2026-12-01, user.** Confirmed in the emulator: every check above holds.
