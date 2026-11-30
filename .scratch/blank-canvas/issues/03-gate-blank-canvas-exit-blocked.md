# 03: The gate is a blank canvas and its exit is blocked

**What to build:** The first disconnect, done by hand on the smallest zone of Stage 1, the gate. The gate gets its own
Gauntlet script file, map script file and text bank, its header names them in place of the vanilla ones, and its
events are rewritten to hold only its warps and one new NPC. That NPC stands so that the door to Route 19 cannot be
reached, and says that the way is closed. It is the first Gauntlet NPC, script and message, and the pattern later
stages copy. Nothing vanilla is left in the gate: no attendant, health check or news board. The vanilla script file
and text bank of the gate are not edited.

This ticket carries the spec's main risk: appending a script file and a text bank to the game's lists has never been
tried. A zone's map script file must stay the entry right after its script file.

It also reserves the Gauntlet files of the other eleven zones of Stage 1 (the city, its eight interiors, the Pokémon
Center and the gym): empty script files, map script files and text banks, listed and built, with those zones' headers
left pointing at the vanilla files. Tickets 06 to 08 then fill them without each appending to the same lists.

**Blocked by:** 02 (the gate cannot be reached in play until the opening is cut).

**Status:** resolved

- [x] The gate has a Gauntlet script file, map script file and text bank, listed where the packers need them, and the
      branch builds with them.
- [x] The gate's header names the Gauntlet script file and text bank.
- [x] The gate's vanilla script file and text bank are unchanged.
- [x] The gate's events hold only its warps and the one Gauntlet NPC.
- [x] The NPC has a script that shows one message from the Gauntlet text bank saying the way is closed.
- [x] Empty Gauntlet script files, map script files and text banks exist for the other eleven zones of Stage 1, listed
      and built, and those zones' headers are unchanged.
- [x] The naming of Gauntlet script files, entries, text banks and messages is chosen and used the same way for all
      twelve zones.
- [x] What was learned about appending to the lists is added to this ticket's comments, and the spec's note about it
      is updated.

**For the user to confirm in the emulator:**

- [x] Walking into the gate starts nothing: no health check, no attendant, no news board.
- [x] The NPC blocks the door to Route 19, and no path leads past it.
- [x] Talking to the NPC shows its line.
- [x] The door back to Aspertia City works.

If the vanilla town's own triggers keep the player from reaching the gate, these wait until ticket 06 is done.

## Comments

**2026-11-30, agent.** Built on `gauntlet`. The ROM builds, and the emulator checks above are left for the user.

Two things differ from what this ticket says, both decided by the user on 2026-11-30:

- **Three guards, not one NPC.** The door to Route 19 is three tiles wide (tiles x 4 to 6 at z 1), and the room in
  front of it is eight tiles wide, so no single tile closes it. Three policemen (`OBJ_CODE_POLICEMAN`) stand side by
  side on x 4 to 6 at z 2, facing the room, and all three run `GauntletAspertiaGate_Npc_ExitGuard`. The gate's events
  hold its two warps and those three NPCs. The other choices were one NPC with a trigger line, or one of the game's
  four actors that are three tiles wide.
- **The news board's gimmick is removed.** The board was two things: a background event that opened it, and the
  zone's gimmick (12, `field/gimmick/gimmick_gate.c`), which puts the electric board on the wall and scrolls vanilla
  news on it. A gimmick is not an event, so rewriting the events left it. `ZONE_ASPERTIA_GATE` is out of
  `res/field/zone_gimmicks/zone_gimmicks.json`, so the zone has no gimmick. Its row in
  `res/field/gate_boards/gates.json` stays, since only the gimmick read it. The wall may look bare where the board
  hung. Aspertia City has a gimmick too (53), which is ticket 06's to look at.

The naming, the same for all twelve zones, from the file's name as the game's own are (`docs/scripts.md`):

| | File | Constant | Names inside |
| --- | --- | --- | --- |
| Script file | `res/field/scripts/gauntlet_<zone>.s` | `SCRIPTS_GAUNTLET_<ZONE>` | `Gauntlet<Zone>_<Kind>_<What>` |
| Map script file | `res/field/scripts/init_gauntlet_<zone>.s` | `SCRIPTS_INIT_GAUNTLET_<ZONE>` | |
| Text bank | `res/text/script/gauntlet_<zone>.txt` | `SCRIPT_TEXT_GAUNTLET_<ZONE>` | `Gauntlet<Zone>_Text_<Words>` |

The gate's are `gauntlet_aspertia_gate.s`, with the entry `GauntletAspertiaGate_Npc_ExitGuard`, and
`gauntlet_aspertia_gate.txt`, with the message `GauntletAspertiaGate_Text_WayClosed`, "The way to Route 19 is
closed." The other eleven zones have the same three files, empty: `ScriptEntriesEnd` alone, `MapScriptsEnd` alone,
and a text file with no line. Their headers still name the vanilla files.

**What was learned about appending to the lists:**

- **It works.** `generated/field_scripts.txt` and `generated/script_text_banks.txt` are what order the two archives,
  and both packers follow them. Twenty-four constants at the end of the first and twelve at the end of the second
  took the script archive from 1,289 files to 1,313 and the text archive from 676 to 688. Every vanilla member of
  both is still the ROM's byte for byte, except the new-game script that ticket 02 changed. The game loads both by
  number, and nothing in the code holds either count.
- **A file that is not listed is silently left out.** The packers build what the lists name, so a `.s` or `.txt`
  that no constant names is not packed and nothing says so. A constant with no file does stop the build. The
  spec's story 30 is still open.
- **The events packer needed a change.** `tools/data/event_data.py` refused an event whose script was not an entry
  of the file named after the zone. It now takes the script file that the zone's header names, so the gate's events
  can name entries of `gauntlet_aspertia_gate.s` and can no longer name the vanilla file's. The packing of the
  events now depends on `res/field/zones` too. `tools/data/test_event_data.py` tests the lookup.
- **The map script file is read by nothing.** A header's map script file is the one after its script file only
  because `zone_data.py` writes it so, and the game never loads it: the map scripts that run are the `init_scripts`
  of the zone's events. The Gauntlet ones keep the order anyway, and a zone's map script table is emptied in its
  events file.
- **Three bootstrap tools would not survive the longer lists**, and none is part of the build:
  `tools/script/field_script.py disasm` and `tools/text/text_data.py unpack` stop when the ROM's archive and the
  list differ in length, and `tools/data/make_constants.py` writes the lists again from the ROM, without Gauntlet's
  constants.

Checked in the built archives, not in the emulator: the gate's header names script file 1309, map script file 1310
and text bank 686; its events are no background event, three NPCs, two warps, no trigger and no map script; its
text bank holds the one message. Every file compiles with no warnings (`compile_all.py --version b2_us`: 1792 of
1792), and the tools' tests pass.

Left for the user: the emulator checks above. The vanilla town is still there, so its own triggers may keep the
player from the gate until ticket 06.

**2026-11-30, user.** Confirmed in the emulator, on the ROM of `9b8a7f3fb5`, that the gate works: nothing starts on
walking in, the three guards close the door to Route 19, a guard says its line, and the door back to Aspertia City
works.
