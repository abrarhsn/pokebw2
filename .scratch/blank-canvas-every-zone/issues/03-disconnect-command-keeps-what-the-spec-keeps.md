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

- [ ] The allowed list's schema has a mark for a script whose events the command keeps, and the list holds the
      nurse's, the boulder's, the elevators' and the grotto entrances' scripts with it.
- [ ] On a made-up zone with a nurse and other NPCs, the command keeps only the nurse, with id 0 at her tile.
- [ ] On a made-up zone with boulders among other NPCs, the command keeps the boulders with their ids, positions
      and flags unchanged.
- [ ] On a made-up zone with a background event running a kept global script and others running zone scripts, the
      command keeps only the first.
- [ ] On a made-up zone with an encounter table, the header names none afterwards and the table's file is unchanged.
- [ ] A zone already disconnected is left alone, as before.
- [ ] The stage check accepts what the command leaves.
- [ ] The command's tests cover each of the above, and the tools' tests pass.
- [ ] The documents that describe the command say what it keeps.
