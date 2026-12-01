# 17: Every zone passes as a whole

**What to build:** The work is finished and stays finished. The reachability check runs in the build beside the
stage check, so from now on a place that drops out of reach stops the build, as a zone that regains vanilla content
already does. The built data is checked once across all 615 zones, the documents say how things now stand, each open
note of the spec is settled or carried forward, and the user plays the result in one sitting.

**Blocked by:** 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16.

**Status:** resolved

- [x] The reachability check passes on the real tree: every zone is reachable from where a new game starts, or is on
      the out-of-reach list with its reason.
- [x] The build runs the reachability check, and a zone that cannot be reached stops it. A trial is written in this
      ticket's comments: what was broken, what the build printed, and that it built again once restored.
- [x] The built events archive, dumped back, shows across all 615 zones no NPC other than the nurses, the boulders
      and the travel NPCs, and no background event, trigger or map script that is not part of travelling.
- [x] Every global script that a kept event runs is on the allowed list with what it is kept for.
- [x] The stage document says what a blank canvas is now, what is already done for every zone, how travel is kept,
      and what the two checks test.
- [x] The corrections to ticket 06 of `.scratch/blank-canvas/` are written there: the whiteout's script 2 belongs to
      Nuvema Town's respawn and not the League's, and the Abyssal Ruins' table holds global script numbers.
- [x] Each item under the spec's "Still to settle" is marked settled, with what was found, or recorded as still
      open.
- [x] The oddities the spec leaves as they are were looked at once in the built game's data and are listed in this
      ticket's comments as they now stand: the Plasma Frigate's boarding warps, Victory Road's badge gates, Route 10
      and the Day Care.
- [x] The branch builds with no compiler warnings, checked on every file, and the tools' tests pass.
- [x] Nothing was pushed to `main`.

**For the user to confirm in the emulator**, in one sitting from a new game:

- [x] Walk out of Aspertia's gate to Route 19, with no wild battle in the grass.
- [x] Take the ferry from Virbank City to Castelia City.
- [x] A Pokémon Center's nurse heals and its PC works.
- [x] A gate that had a news board shows none.
- [x] One gym with a kept mechanism can be crossed and left.
- [x] One cave can be walked through with nothing starting.
- [x] Fly to a city on the other side of the region, and Surf once.
- [x] Saving, resetting and continuing returns to the same place.

## Comments

### 2026-12-01, the implementer of ticket 17

**The reachability check is in the build.** `reachability_check.py` takes `--stamp`, as the stage check does: a pass
writes the stamp and prints nothing, and a failure removes it and prints the report. `configure.py` runs it as
`reachability_check.py --stamp build/reachability.ok` ("Checking that every Gauntlet zone can be reached"), with every
file it reads as an input (the zones' headers and events, the matrices, the Gauntlet script files, `global_new_game.s`,
the town map's places, the out-of-reach list and its schema, `generated/*.txt`) and its imports, and the ROM depends on
`build/reachability.ok` beside `build/stages.ok`. Two tests, on made-up trees, cover the stamp. On the real tree it
prints `Every zone can be reached or is on the out-of-reach list (615 zones: 478 reached, 137 listed)`.

**The trial.** I pointed `route_3.json`'s warp 2, the one way into the Day Care house (`ZONE_ROUTE_3_3`), at
`ZONE_ROUTE_3` instead, and ran `ninja`. It packed the zones, passed the stage check, and stopped:

```
[3/5] Checking that every Gauntlet zone can be reached
FAILED: [code=1] build/reachability.ok
.../python3.12 tools/gauntlet/reachability_check.py --stamp build/reachability.ok
Out of reach from ZONE_ASPERTIA_CITY, by place:
PLACE_ROUTE_3:
    ZONE_ROUTE_3_3
1 zone out of reach in 1 place, 0 listed but reached, 0 map changes not read
ninja: build stopped: subcommand failed.
```

`build/reachability.ok` was gone and the ROM was not built. With the file restored (`git checkout`), `ninja` built the
ROM again and wrote the stamp.

**The built events archive**, dumped back with `events_census.py` after a full build of this branch:

```
615 zones' events in build/b2_us/files/a/1/2/6
NPCs: 117 in 63 zones
    65 FieldMove_Global_StrengthBoulder
    20 PokemonCenter_Global_Nurse
    23 travel NPCs, each under its own Gauntlet label: the ferry's two attendants, the planes' three and the boats'
       four NPCs, the Anville train's two depot agents, Unity Tower's two elevator attendants and Clay Tunnel's ten
       mine cart workers
     9 GauntletIcirrusCity2_Npc_Barrier, the invisible objects that the gym's switches move
Background events: 97 in 48 zones
    56 Elevator_Global_* (22 scripts), 33 ExamineFlag_Global_* (20 scripts, the grottoes' entrances)
     8 Gauntlet: Driftveil's gym, its lift switch and four elevator switches, its entrance's lift switch; the League's
       statue and the lift's way back up
Triggers: 88 in 32 zones, every one Gauntlet's: the Abyssal Ruins' four dive-outs and eight stairs, the Anville
    train's, Gear Station's exit, the grotto's way out, the ruins' doorway and its five chambers' exits, Icirrus's
    eleven, Nimbasa's four coaster switches and two stadium pads, Opelucid's 33, the frigate's six pads, the League's
    eight, Relic Castle's two quicksands, Victory Road's walk into the League
Map scripts: 27 in 15 zones, every one Gauntlet's: the ruins' entrances' shimmer, the Anville platform's train, Gear
    Station's walk-in and Nimbasa City's half of it, the coaster's two, Opelucid's reset, the League's rooms' camera
    and pads, the Underground Ruins' next chamber, Victory Road 20's boulders
Warps: 1089 in 472 zones
```

(The tool lists each label on its own line; the full output is summed here.) So no NPC but the nurses, the boulders,
the travel NPCs and Icirrus's barrier objects, and no background event, trigger or map script that is not travel or a
kept mechanism, in any zone. No vanilla label, trainer or "script N of <file>" appears.

**The allowed list.** The 44 global scripts that the built events run (the nurse, the boulder, the 22 elevator scripts
and the 20 grotto entrances) are all on `res/gauntlet/global_scripts.json`, each with its `for`. The one entry that no
event runs is `PcAccess_Global_UsePc`, whose `for` says that the PC's map tile starts it. No Gauntlet script calls a
global script. The global scripts the engine starts by itself (the field moves' prompts, Dive) are not events, and the
stage check can't see them; the Abyssal Ruins' step scripts were the one set of those that showed vanilla lines, and
they are off (ticket 15).

**The documents.**
- `docs/stages.md` says what is already done for every zone (the counts above, the placeholder party and Fly), how
  travel is kept (trips, mechanisms, global scripts, rooms in a fixed order, the thin C hooks), and what the two checks
  test and that both run in the build, with what the reachability check over- and understates.
- `.scratch/blank-canvas/issues/06-...` has the two corrections: the whiteout's script 2 is for respawn index 1,
  Nuvema Town's, and the Abyssal Ruins' table holds global script numbers.
- The spec's "Still to settle" list: every item is marked settled with what was found and the ticket; the decisions the
  user took while building are listed; what is still open is carried forward (the mine cart workers' reset, the
  reachability check's limits, Anville's platform, Castelia's shut shortcut, Join Avenue's background events, the game
  clear's script 0x20). Where the agreed text is now wrong (eighteen gates, not seventeen; the PWT's and Pokéstar's
  rooms reachable; 96 unused zones, not 61, and 137 zones listed; the global scripts kept; the C changes beyond the
  planned one), a dated correction says so, and the agreed text is left as it was.

**The oddities the spec leaves as they are, as they now stand in the built data.**
- **The Plasma Frigate's boarding warps.** Four zones keep warps onto the frigate, at their data tiles on every save:
  the PWT's warp 3 (tile 199, 494) and Route 21's warp 2 (tile 800, 241) to `ZONE_PLASMA_FRIGATE`, P2 Laboratory's
  warp 1 (tile 729, 716) to `ZONE_PLASMA_FRIGATE`, and Giant Chasm 4's warp 2 (tile 42, 49) to the deck,
  `ZONE_PLASMA_FRIGATE_11` (its warp 3 leads into `_6`). Vanilla's map scripts moved the PWT's and Route 21's by story
  state (`ObjInitWarpGPosition` in `pwt.s` and `route_21.s`); with those scripts gone, nothing moves or hides any of
  them. No script left sets the map replacements that draw the ship in the overworld (events 4 to 6,
  `EVENT_MAP_REPLACE_TABLE`, conditions 7 to 9 of `replacements.json`); the new game's setup sets only events 0 and 1,
  the second of which picks the frigate's interior maps. The reachability check reaches the frigate from the PWT.
- **Victory Road's badge gates.** Victory Road keeps gimmick 44, which draws the nine gates closed or open by works
  0x40e4 to 0x40ec (`gimmick_badge_gate.c`, open at 2). A new save has them at 0 and nothing sets them, so all nine are
  drawn closed. What checked the badges was the zone's ten triggers (`VictoryRoad_Trigger_BasicBadge` and the rest),
  and the built archive has no trigger in Victory Road, so the gates can be walked through.
- **Route 10.** Its three cells in the overworld's grid (x 13 to 15, row 3, beside Opelucid City) are
  `MAP_MODEL_OVERWORLD_2_MAP_OUTTREE`, the filler map of trees, with no walkable tile. So it is closed by its
  collision, as the spec says. The reachability check still counts it reached, across its border with Opelucid City,
  since it works on zones.
- **The Day Care.** Route 3's warp 2 still leads to `ZONE_ROUTE_3_3` in the data, and Gauntlet's C skips it
  (`IsWarpIntoDayCare` in `GetWarpAtPosition` and the other lookups, `event_data_system.c`), so the door stays closed.
  The reachability check counts the Day Care reached through that warp, since it reads the data, not the C.

Neither Route 10 nor the Day Care is on the out-of-reach list, and the check passes with both counted as reached. If
the user wants the list to be exact, the check could skip warps into the Day Care as the C does and both zones could
go on the list with their reasons; I left that as it is, since the spec leaves both oddities as they are, and carried it
forward in the spec's open items.

**Build and tests.** `python3 configure.py && ninja` builds `build/pokeblack2_us.nds` from a clean tree, with both
checks in it. `compile_all.py --version b2_us -j 6`: 1794 of 1794 compiled, no warning (no C changed in this ticket).
`unittest discover -s tools/gauntlet -t .`: 97 tests, OK. `unittest discover -s tools -t .`: 363 tests, one error,
`tools/build/test_restore_dsprot_veneers.py`, which can't import its module from the root, as ticket 03 found before
this work; run from `tools/build` its 8 tests pass. Nothing was pushed anywhere.

### 2026-12-01, the code review's fixes

**Route 10 and the Day Care are out of reach, as in the game.** The review asked for the list to be exact, which
settles what this ticket carried forward. The reachability check now skips a warp into the Day Care (`DAY_CARE`, as
`IsWarpIntoDayCare` does in the C) and crosses no border with a cell whose map is a filler of trees (`FILLER_MAPS`:
`MAP_MODEL_OVERWORLD_2_MAP_OUTTREE` and `..._OUTTREE1`, whose `terrain_0.csv` tiles are all `0x810001`, with the
collision flag, bit 16, set on every one). Only Route 10's three cells hold a zone on those maps; the other 60 filler
cells have none. Both zones are on `res/gauntlet/out_of_reach.json`, each in a group of its own with its reason (Route
10 closed by its collision, the Day Care's door closed by the no EXP work), and the check prints `Every zone can be
reached or is on the out-of-reach list (615 zones: 476 reached, 139 listed)`. Two tests on made-up trees cover the
filler border and the Day Care's warp. `docs/stages.md` and the spec's open item say the same.

**Boxes outside the emulator sections that only the emulator can tick.** Some tickets' boxes above their "For the user
to confirm in the emulator" sections ask for behaviour that tools cannot show, so they stay open for the user's play:
- Ticket 01's first: starting entry N of a file with fewer than N entries runs nothing and the event ends normally.
  The tests compile the check and run it on made-up and built files, but the event's ending is seen only in the game.
- Ticket 11's three: every ride of Castelia's gym carries the player, every car of Nimbasa's roller coaster rides to
  its stop and the four switches change the track, and leaving and entering either gym again leaves the rides working.
- Ticket 13's first three: Icirrus's three switches flip, Opelucid's statue steps, button and starting pose work, and
  Mistralton's cannons fire, each gym crossed to its far end.

**Known and left as they are.**
- Caitlin's room: besides `GimmickCaitlin_ShowSavedState`, which is guarded (ticket 10), three functions take actor 0
  and would write through the null pointer `FindFieldActor` returns now that the rooms' NPCs are gone:
  `CallShauntalRoomChangeEvent`, `CallMarshalPlatformEvent` and `DropCaitlinActor`. Only scripts call them, and no
  Gauntlet script does, so they are not guarded. A stage that brings the rooms' events back must guard them or put an
  actor 0 there.
- `docs/scripts.md`'s correction of `VMJumpIf CMP_STACK` (it jumps when the comparison is FALSE, ticket 07) is on this
  branch only. `main`'s copy still says TRUE, so the two diverge on that line until `main` gets the correction; a merge
  of `main` that touches the paragraph needs this branch's side kept.

**2026-12-01, user.** Confirmed in the emulator: every check above holds.
