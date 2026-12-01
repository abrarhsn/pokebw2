# 05: The gates' news boards and Join Avenue's NPCs are gone

**What to build:** No gimmick shows vanilla content by itself. A gimmick is not an event, so emptying a zone's events
leaves it running. Two kinds show vanilla content with no script asking:

- the gate's news board, which scrolls vanilla news on entering, still on seventeen gates (Aspertia's went with
  Stage 1);
- Join Avenue's two, which spawn shop NPCs and visitors with global scripts.

Both are removed by taking the zones' entries out of the zone gimmicks' data, which is one line each to put back.
Every other gimmick stays, including Aspertia City's seasonal models, whose open decision this settles.

Before Join Avenue's two go, the one remaining reader of their state outside Join Avenue's own script commands is
read. If anything that can still run depends on that state, it is raised with the user before the entries are
removed.

This waits for ticket 04 because a gate's vanilla scripts may use the board's commands, and they must be gone first.

**Blocked by:** 04.

**Status:** ready-for-agent

- [x] None of the seventeen gates has a gimmick, and entering one draws no board.
- [x] Join Avenue's two zones have no gimmick, and no NPC or visitor appears in them.
- [x] What else read Join Avenue's gimmick state, and why removing it is safe, is written in this ticket's comments.
- [x] Every other zone keeps its gimmick.
- [x] The branch builds.

**For the user to confirm in the emulator:**

- [ ] A gate that had a news board shows a blank wall, and can be walked through.
- [ ] Join Avenue can be walked from end to end with nobody in it.

## Comments

**2026-12-01, the implementer (branch `bce-05`).**

What was removed: the 20 entries of `res/field/zone_gimmicks/zone_gimmicks.json` with gimmick 12, 33 or 34, 99
entries down to 79. The gates are eighteen, not seventeen: vanilla had nineteen news boards, and Aspertia's was the
only one gone. They are Undella, Accumula, Nimbasa (two), Nacrene, Black (two), Opelucid (two), Bridge (four: `_2`,
`_GATE`, `_GATE_4`, `_GATE_5`), Castelia, Route (two) and Virbank (two) gates. Join Avenue's are `ZONE_JOIN_AVENUE`
(33, `JoinAvenueField_*`) and `ZONE_JOIN_AVENUE_2` (34, `JoinAvenueField0_*`). Each entry is one line to put back.

Checked with tools: the built `a/1/0/2` matches the source, has no gimmick 12, 33 or 34, and holds every other entry of
before in its order, Aspertia City's 53 included. The stage check now stops the build on a zone with one of these three
gimmicks (`VANILLA_GIMMICKS`, reason "vanilla gimmick"), tested on the made-up tree both in a stage and outside one; the
build reads `zone_gimmicks.json` for it. Without its gimmick a zone's gimmick ID is -1, so `Field_InitGimmick` runs
nothing: no board is created (`ElectronicBoard_Create` is only called from `GimmickGate_CreateWork`) and no Join
Avenue person or NPC exists (`JoinAvenuePeople_Create` and `JoinAvenueNPC_Create` are only called from the two
gimmicks' setups). The gate's board commands (`GimmickGateViewBoard`) were used only by vanilla gate scripts, which
ticket 04 took out of play.

**What else read Join Avenue's gimmick state, and why removing it is safe.** The state is the field's gimmick work
block, passwords 1 (gimmick 33) and 0 (gimmick 34). Outside `join_avenue_field.c` it is reached only through
`JoinAvenueField_Get*`/`JoinAvenueField0_Get*`, `JoinAvenueSystem_Get` and `Field_CheckGimmickWorkPassword`, and every
caller is a command of script plugin 8 (Join Avenue's). The one outside Join Avenue's own command files is
`ScriptCommand_Medalinfo_ShowMedalInfo` (`script_facility_script_command_medal_info.c`, the ROM's
`scrcmd_medalinfo.c`), whose `JoinAvenueCommand_GetMedalPerson` takes the people from the work block. Without the
gimmick it would pass NULL people and crash, so who runs it was traced: its macro `ShowMedalInfo` appears once, in
`JoinAvenueShop_Global_Talk` (`global_join_avenue_shop.s`). Plugin 8's commands are used only by `join_avenue.s` and
`join_avenue_2.s` (vanilla, disconnected) and `global_join_avenue_shop.s`, whose scripts (10685 to 10734) run only from
the actors the two gimmicks spawn: `join_avenue_npc.c` sets 10694/10695 and `join_avenue_people.c` sets each person's
from the data, and no other C, event or allowed global script starts one. With the gimmicks gone nothing can run it.

What still runs in Join Avenue without the gimmick reads the save, not the gimmick: `GameData_UpdateJoinAvenueForZone`
(person lists, the season, an activity record), `map.c`'s season and records, and `Field_LoadJoinAvenue`, which draws
each occupant's shop into the map (none on a new save) and moves the shops' background events. **Found, not caused by
this ticket:** that last step, `JoinAvenueMapCreate_MoveShopEntities`, calls `SetBGEntityLocation` for background
events 0 to 7, and Join Avenue has none since ticket 04. The function's bound is `entityCount >= index` (a vanilla
off-by-one), so index 0 passes with a count of 0 and writes into the first record after the empty list, which is
`warps[0]`, the exit to `ZONE_ROUTE_4`, in memory: on a new save its x, z, width and height become 0. From the code,
the exit should still work, since `warps[1]` (to `ZONE_ROUTE_4_16`, Route 4's sub-zone, at the same tiles) takes it;
the emulator check below covers it. A Gauntlet stage that
puts a background event or an NPC into Join Avenue would have its first one moved instead. Raised with the session
that runs the tickets.

For the user in the emulator: walking into a gate that had a board, and through Join Avenue and out by Route 4.
