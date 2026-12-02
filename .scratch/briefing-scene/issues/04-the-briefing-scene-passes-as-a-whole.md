# 04: The Briefing scene passes as a whole

**What to build:** The scene is finished and the user has seen it finished. The user plays the spec's emulator
checklist from a new game, once taken by force and once gone willingly, and settles what was left to their eye and
ear: the explanation's music, the dive's music and where it starts, the strength of the shake, and the wording of
every line. Each choice is put in, the documents say how things now stand, and each open note of the spec is settled
or carried forward.

This ticket needs the user at the emulator, so an agent prepares it and cannot close it alone.

**Blocked by:** 03.

**Status:** resolved

- [x] The spec's checklist of fifteen items (`.scratch/briefing-scene/spec.md`, Testing Decisions) passes in the
      emulator, played by the user, on both branches and for both genders.
- [x] The explanation's music and the dive's music are the user's choices, and so is where the dive's starts.
- [x] The shake's strength is the user's choice.
- [x] The dialogue is as the user edited it, in the text bank, including whether lines 25, 37 and 46 stay, and it
      still does not say how the men knew of the debt, who it is owed to or what caused it.
- [x] Each of the spec's "not checked" notes has its answer written beside it, and anything the user chose to leave
      is carried forward by name.
- [x] The built-data test passes, and so do the night's test, the new game's test, the stage check and the
      reachability check.
- [x] The scripts and stages documents say what follows the Recruitment scene, what the Briefing scene is, and what
      saved work it has.
- [x] The branch builds with no compiler warnings, with the designer's switch and without it.
- [x] The spec's status and every ticket's say that the work is resolved.

## Comments

### 2026-12-02: passed

The user played the scene in melonDS after line 0 was dropped (ticket 01's note) and confirmed it works, keeping
everything as built: both pieces of music (`SEQ_BGM_E_N_SWAN` for the explanation, `SEQ_BGM_D_01` from line 53),
the shake's strength, the staging, and the dialogue with lines 25, 37 and 46. The spec and every ticket are resolved.
