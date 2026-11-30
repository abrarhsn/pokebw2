# 03: The disconnect command keeps what the spec keeps

**What to build:** One run of the disconnect command makes a zone a blank canvas as this spec defines it, with
nothing to put back by hand. Today the command leaves a zone with only its warps, and Aspertia's nurse was restored
by hand. After this ticket the command:

- keeps every event, NPC or background event, that runs a global script the allowed list marks as kept;
- gives a kept nurse id 0 and leaves her tile and facing alone, since the whiteout's healing scene finds her by
  position;
- leaves every other kept event exactly as vanilla has it, id included, because a Strength boulder's saved position
  is found by its zone and NPC id;
- sets the zone header's encounters to none, and leaves the encounter table's file untouched;
- still leaves alone a zone that is already disconnected.

The allowed list of global scripts gains the mark and the entries: the nurse (already there), the Strength boulder's
script, the 22 building elevator scripts and the 20 Hidden Grotto entrance scripts, each with what it is kept for.
The PC's entry stays unmarked, since no event runs it. `travel-inventory.md` names the scripts and the zones.

No real zone changes in this ticket. Ticket 05 runs the command.

**Blocked by:** None (can start immediately).

**Status:** ready-for-agent

- [x] The allowed list's schema has a mark for a script whose events the command keeps, and the list holds the
      nurse's, the boulder's, the elevators' and the grotto entrances' scripts with it.
- [x] On a made-up zone with a nurse and other NPCs, the command keeps only the nurse, with id 0 at her tile.
- [x] On a made-up zone with boulders among other NPCs, the command keeps the boulders with their ids, positions
      and flags unchanged.
- [x] On a made-up zone with a background event running a kept global script and others running zone scripts, the
      command keeps only the first.
- [x] On a made-up zone with an encounter table, the header names none afterwards and the table's file is unchanged.
- [x] A zone already disconnected is left alone, as before.
- [x] The stage check accepts what the command leaves.
- [x] The command's tests cover each of the above, and the tools' tests pass.
- [x] The documents that describe the command say what it keeps.

## Comments

**2026-11-30, agent.** Built on `bce-03`, test first, in `tools/gauntlet/test_disconnect_zone.py` (23 tests: a made-up
Pokémon Center, cave and tower beside the town, house and gate, and the repository's allowed list).

- The mark is `keep` in `res/gauntlet/global_scripts.schema.json`, with two values: `"as vanilla"` keeps the event
  exactly as it is, id included; `"with id 0"` sets an NPC's id to 0 and changes nothing else. The nurse has `with id
  0`; the boulder (`FieldMove_Global_StrengthBoulder`), the 22 `Elevator_Global_*` and the 20 `ExamineFlag_Global_*`
  have `as vanilla`, each with its zones in `for`; the PC has no mark. A test reads `global_elevator.s` and
  `global_examine_flag.s` for the expected entries, so the list can't drift from them.
- Only NPCs and background events are kept, as the ticket says; every trigger and map script still goes.
- The header's `encounters` becomes `null`; `enc_slot`, which shares the field's 16 bits but is its own value, is
  left. A header whose `encounters` is already `null` is left as it is, with no line printed.
- Built for ticket 04's run: `--all` in place of the zones takes every header of `res/field/zones/`, and a run of
  several zones ends with `disconnected N zones and left M alone`. `main` returns its status, so the tests drive the
  command line.
- One guard added: the command refuses, changing nothing, when the NPCs it would keep in a zone would share an id
  (a nurse moved to 0 beside a boulder with id 0). No real zone does: a survey found 20 nurses, none in a zone with
  another kept NPC.
- A dry run of `--all` on a copy of the real tree, in the scratchpad, disconnected 603 zones and left Aspertia's 12
  alone, leaving 88 NPCs (20 nurses, 65 boulders and the gate's 3 Gauntlet guards), 89 background events (56 elevator,
  33 grotto) and no trigger or map script. 17 nurses get id 0 from another id.
- Open for ticket 04: `aspertia_city.json` was disconnected before this ticket and still names
  `ENCOUNTERS_ASPERTIA_CITY`. The command leaves an already disconnected zone alone, encounters included, as this
  ticket says, so a run will not clear it, and the stage check's new encounter rule will catch it.
- `tools/build/test_restore_dsprot_veneers.py` fails to import under `unittest discover` from the root, on `gauntlet`
  too, which this ticket doesn't touch; every other tools test passes.
