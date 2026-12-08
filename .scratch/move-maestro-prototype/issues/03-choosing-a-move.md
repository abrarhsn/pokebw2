# 03: Choosing a move

**What to build:** The menu's first step, with the buttons. The Move Maestro's screen opens on a list of the moves on
offer, Flamethrower and Surf, each row with the move's name and its type's icon, the cursor on the first. A panel
shows the highlighted move as a Base move: its name, its type icon, its category icon, and rows for power, accuracy,
PP, priority, target and effect, then the game's own description. Every value is one value in the normal colour.
Flamethrower reads 95, 100, 15, 0, one target and a 10% burn; Surf reads 95, 100, 15, 0, all adjacent and no side
effect, said plainly.

The D-pad moves the cursor with the game's sound, behaving at the ends of the list as the game's own lists do. As
the cursor goes from one move to the other the panel changes and the background changes with it: flames drifting
upward for Fire, waves drifting sideways for Water, with the change of type as ticket 01 approved it (a short
cross-fade, or the fallback its notes named). B closes the menu as in ticket 02. A does nothing yet.

A Base move's values are read from the game's move data each time the panel is drawn, and its name and description
from the game's text banks; Gauntlet's table says only which moves are on offer. The menu's own words, the row
labels and "One target", "All adjacent" and the line for no side effect, are lines of the island's text bank, not
strings in C. The panels, the rows and the cursor are the approved art, and the type and category icons are the
game's, shown as sprites. The background's art and code take a type as their key, so a third type would be a new
motif and a new palette and nothing else.

The spec has the decisions (`.scratch/move-maestro-prototype/spec.md`). The layout is ticket 01's.

**Blocked by:** 02 (the Move Maestro opens an empty screen).

**Status:** resolved

Criteria marked "(from the code)" are what the code, the tests and the built data say; nobody has run the ROM for them,
since the user waived the look in the emulator and asked for the work to go straight on (see the comments).

- [x] The menu opens on a list of Flamethrower and Surf, each with its name and type icon, the cursor on
      Flamethrower. (The order tested on the host; the drawing from the code.)
- [x] The panel shows Flamethrower's name, type icon, category icon, 95 power, 100 accuracy, 15 PP, priority 0, one
      target, a 10% burn and the game's description. (The numbers tested on the host as the menu reads them; the
      drawing from the code.)
- [x] On Surf the panel shows Surf's data, all adjacent as its target, no side effect, and the game's description.
      (As above.)
- [x] The D-pad moves the cursor with the game's sound, and input is ignored while the screen fades in or out. (From
      the code.)
- [x] The background is Fire's on Flamethrower and Water's on Surf, each drifting its own way, and the change between
      them is as approved. (From the code: the approved cross-fade, BG2 over BG3.)
- [x] The screen matches the approved mock-ups of the list of moves: layout, panels, cursor, colours. (The layout
      constants, text colours, panel tiles and Back button tested against the mock-ups' and panels.json; not seen.)
- [x] All text is readable over both backgrounds at every moment of their drift. (From the code: every line but the
      header's sits on an opaque panel, and the header is the approved white with a dark shadow; not seen.)
- [x] B closes the menu as before, and it still comes back clean after ten openings. (From the code: everything the
      screen makes is freed, its tile reservation released and the blend reset.)
- [x] The values on screen are read from the game's move data, not written in Gauntlet's tables. (Tested: a change to
      the stubbed move data is what the menu reads.)
- [x] The tests of ticket 02 still pass, and the build has no compiler warnings and passes both of its checks.

## Comments

**2026-12-08, the implementer.** Built in `move-maestro-prototype-03`. The user waived the emulator look and asked for
the work to go straight on, so nothing here has been seen running; the checklist says which criteria come from the
code alone.

What was built:

- `src/gauntlet/gauntlet_move_maestro.c` (header in `include/gauntlet/`), with no graphics: `sOffers`, the one table of
  the moves on offer, and `GauntletMoveMaestro_ReadBaseMove`, which reads a move's numbers from the game's move data
  with `PML_MoveGetParam` each time. Ticket 04 grows the offer's row with its Move variants and adds the comparison
  here, where the host test already compiles it.
- `gauntlet_move_maestro_screen.c` draws step one: the panels and the Back button on BG1 from the approved tiles, the
  list's rows with the cursor's on the highlighted move, text in four BmpWindows on BG0, the type and category icons as
  sprites of the common menu archive, and the background with the cross-fade.
- `tools/gauntlet/test_move_maestro_menu.py`, 8 tests: the moves on offer and their numbers on the host, that the menu
  follows the move data, and the screen's constants against the mock-ups, the palette and panels.json.

Decided here:

- **The menu's words are in the island's text bank,** which C loads as `SCRIPT_TEXT_GAUNTLET_DEBUG_ISLAND` from
  `ARCID_SCRIPT_MESSAGE`; no Gauntlet bank was needed. Lines for the six row labels, the two targets and "Other", "None",
  six conditions and "Other" each with its chance ("Burn 10%"), a number, a signed number either way and "---" for a
  power or accuracy that is no number. A target or condition not in the screen's two small tables reads "Other".
- **Cursor:** the game's `CursorMove`, which takes touch rectangles as well as the D-pad, so ticket 05 adds its Back
  button as a position and decides what a touch does without restructuring. The D-pad moves on presses and repeats
  with `SEQ_SE_SELECT1`, the sound of the field's lists, and stops at both ends as they do, silently. A touched row is
  already highlighted as if the cursor had moved to it, with no sound; A and a touch choose nothing yet.
- **Icons:** each move on offer gets its type icon's characters once, and each category its icon's, so the header's
  type and category icons change by pointing their sprites at those characters, with no write to VRAM mid-frame. The
  type icons' palette (three banks) is loaded at the sub engine's first OBJ palette, as the save report loads its own.
- **VRAM:** the layers now share their tiles from 0 (BG char base 0 for all four): panels at tile 0, the background at
  32, the previous background at 96, 160 tiles reserved from the text layer's allocator; the text's windows take 559 of
  the 608 tiles up to 0x6000 (header 42, list 112, data 195, description 210), and the screens moved to 0x6000-0x7FFF.
  Ticket 04's price window (about 33 tiles) still fits, with about 16 to spare.
- **The cross-fade:** on a change of type the old background is loaded to BG3 (its palette in bank 2) where it had
  drifted, and keeps drifting; the new one loads to BG2 from the start of its drift; the blend goes from 0/16 to 16/0 in
  steps of 2 a frame of the screen. A change during a fade starts a new one from the background shown, a small jump;
  with two moves it needs two presses within 8 frames.
- **The delinks entry** of the new file sits between `actor_g3d_obj.c` and `actor_rail_actor.c` in overlay 36: beside
  the screen's entry, in ARM9 main beside `gauntlet_battle.c`, and at most other boundaries, dsd's link order sort
  found a cycle or a mixed order. docs/scripts.md says so.

Tests: `.venv/bin/python -m unittest discover -s tools/gauntlet -t .`: 269 tests, OK, 5 skipped (the scenes' tests for
a build with `--skip-recruitment-scene`). `compile_all.py --version b2_us`: 1800 of 1800, no warnings. Heap use is not
measured: the screen's font, three message files, word set, two string buffers and about 18 KB of window bitmaps are
of the order of the save report's, which the same field heap holds.
