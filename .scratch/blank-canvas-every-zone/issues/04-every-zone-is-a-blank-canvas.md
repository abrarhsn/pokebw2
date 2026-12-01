# 04: Every zone is a blank canvas, and the build checks it

**What to build:** The whole game is empty of vanilla content. The other 603 zones are disconnected in one run of the
command, so every zone of the game has its own Gauntlet script file and text bank, events that hold only its warps
and what the spec keeps, and no wild encounters. Aspertia's twelve zones lose their encounter tables too, where they
have one. The three guards leave the gate's events, so the player walks on to Route 19; their script and message stay
in the gate's Gauntlet files as the pattern for an exit's block.

The stage check gains rules that hold for every zone of the game, in a stage or not: the header names the zone's
Gauntlet script file and text bank, every event runs a script of that file or an allowed global script, and the
header names no encounter table. The rules about warps and the exit stay for declared stages only, and Aspertia stays
the one declared stage. The build already runs the check, so from this ticket on any zone that regains vanilla
content stops the build.

After this ticket the mainland can be reached only by Fly (ticket 02), until the travel tickets bring the ferry
back.

**Blocked by:** 03.

**Status:** resolved

- [x] Every one of the 615 zones' headers names its own Gauntlet script file and text bank, and no encounter table.
- [x] Every zone's events hold its warps and nothing else but kept events: the 20 nurses with id 0 at their tiles,
      the 65 Strength boulders with their vanilla ids, the elevators' background events and the Hidden Grottoes'
      entrances.
- [x] No vanilla script file, text bank or encounter table changed.
- [x] The gate's events hold no guard, and its Gauntlet script and message for the exit's block are still there.
- [x] The stage check lists a zone outside any stage that names a vanilla script file, a vanilla text bank, an event
      running a vanilla script or an encounter table, and its tests cover each on a made-up tree.
- [x] The stage check passes on the real tree, in the build.
- [x] The state on a new save of the two flags that hide four of Victory Road's boulders is found and written in
      this ticket's comments, and the boulders are visible.
- [x] The built events archive, dumped back, shows no NPC but nurses and boulders, no background event but
      elevators and grotto entrances, and no trigger or map script, in any zone.
- [x] The stage document says what is now done for every zone, and that blocking a stage's exit belongs to the stage
      loop and not to making a blank canvas.
- [x] The branch builds with no compiler warnings.

**For the user to confirm in the emulator**, from a new game:

- [x] The gate is open, and Route 19's grass starts no battle.
- [x] A city reached by Fly has nobody in it, and nothing starts when walking through it.
- [x] That city's nurse heals and its PC works.
- [x] A building elevator takes the player to another floor.
- [x] A Strength boulder can be pushed.

## Comments

### 2026-11-30, the implementer of ticket 04

**The run.** `disconnect_zone.py --all` disconnected 603 zones and left Aspertia's 12 alone: 1,809 new files (a
script file, a map script file and a text bank for each), and `generated/field_scripts.txt` and
`script_text_banks.txt` grow by 1,206 and 603 lines at their ends. 13 nurses were given id 0 from another id. The
command printed a gimmick line for 98 zones, left for ticket 05. By hand: `aspertia_city.json`'s
`ENCOUNTERS_ASPERTIA_CITY` set to `null` (no other Aspertia zone named a table), and the three guards taken out of
`aspertia_gate.json`; `GauntletAspertiaGate_Npc_ExitGuard` and `GauntletAspertiaGate_Text_WayClosed` stay, with the
script's comment saying that no event runs it now and that it is the pattern for the exit's block.

**Checked against the tree before the run** (a script over every events file and `git show HEAD:`): every warp is
unchanged, no trigger or map script is left, the 20 nurses have id 0 and are otherwise as vanilla had them, and every
other kept NPC and background event is identical to vanilla's, id included. `git status` shows no vanilla script file,
text bank or encounter table changed; the only changed `.s` is `gauntlet_aspertia_gate.s`'s comment.

**The stage check** now checks every zone header of `res/field/zones/`, in a stage or not: the Gauntlet script file and
text bank, no encounter table (a new reason, also for a stage's zones), and every event's script. Zones outside any
stage are listed after the stages, under "Outside any stage", and the pass line says "Every zone is a blank canvas (615
zones, 1 stage)". Before the run it listed 6,438 problems in 604 zones (the 603, and Aspertia City's table). The
build's edge already listed every zone's header and events as inputs. With Route 19's table put back for one build,
`ninja` stopped at `build/stages.ok` with that one line; restored, it built.

**Victory Road's boulders.** `victory_road_20.json`'s boulders 0 and 1 have `EVENT_FLAG_VICTORY_ROAD_HIDE_BOULDER_AND_ACE_TRAINERS_A`,
2 and 3 `..._B` (each flag also hid ace trainers that are gone). Nothing sets either flag but the zone's vanilla map
script (`victory_road_20.s`, `L_0014`, run by its type 2 and type 3 map scripts), which sets `_A` on Black 2 (version
23) and `_B` on White 2; the new-game setup script and the C code don't. That map script no longer runs, so on a new
save both flags are clear and **all four boulders are visible**, where vanilla Black 2 showed only 2 and 3 (at x 27,
z 10 and x 33, z 7) and hid 0 and 1 (x 31, z 9 and x 25, z 8). Whether the extra pair blocks a path or a hole was not
traced; raised with the user.

**The built events archive, dumped back** with the new `tools/gauntlet/events_census.py` (it decodes
`build/b2_us/files/a/1/2/6` with `event_data.py`'s reader, finds each zone's file and script file from the built
headers `a/0/1/2`, and names each script from the script files):

    615 zones' events in build/b2_us/files/a/1/2/6
    NPCs: 85 in 49 zones
        65 FieldMove_Global_StrengthBoulder
        20 PokemonCenter_Global_Nurse
    Background events: 89 in 44 zones
        56 Elevator_Global_* (22 scripts, Castelia's and Driftveil's tables and menus)
        33 ExamineFlag_Global_* (20 scripts, the Hidden Grottoes' entrances)
    Triggers: 0
    Map scripts: 0
    Warps: 1089 in 472 zones

So no NPC but nurses and boulders, no background event but elevators and grotto entrances, and no trigger or map
script, in any zone. (The elevator and grotto lines are summed here; the tool lists each script.) Note for ticket 14:
the grottoes' way out was a trigger, so a grotto can be entered and not left until that ticket writes it.

**Build:** `python3 configure.py && ninja` builds with no warnings (no C changed). Tests:
`.venv/bin/python -m unittest tools.gauntlet.test_disconnect_zone tools.gauntlet.test_stage_check
tools.gauntlet.test_events_census tools.gauntlet.test_new_game_start`, 57 tests, OK.

**2026-12-01, user.** Confirmed in the emulator: every check above holds.
