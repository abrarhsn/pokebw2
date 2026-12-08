# 02: The Move Maestro opens an empty screen

**What to build:** The prototype's whole shape, end to end, with nothing in the menu yet. The Move Maestro stands on
the Debug island with Alder's field sprite, two tiles to the left of where the player starts, facing the start.
Talking to him turns him to the player and shows his first line, "Let me show you what a move can become."; the
message closes and the bottom screen fades to a new screen of his own, which shows only the approved Fire background,
drifting upward. The top screen keeps showing the island, with no message box. B closes the screen with the game's
cancel sound: the bottom screen fades back to what it showed before, he says "Come back when you've decided.", and
the player has control again. He can be talked to again at once.

The screen is a new screen of the field's bottom-screen table, added after the last so that every vanilla screen
keeps its number, and a second entry of the list of screens that the existing script command reaches. There is no
new script command. The screen takes its own input while the script that opened it waits, and says when it is
closed. The Move Maestro's C is in Gauntlet's own files, with thin hooks marked as Gauntlet's in the game's. The
background is the first new graphics this branch adds: new members of a graphics archive, packed by the build from
the files ticket 01 left.

The spec has the decisions (`.scratch/move-maestro-prototype/spec.md`). Its notes leave two things to settle here:
how the script waits for the screen to be closed, where the expected way is at most one thin hook where the game
changes the bottom screen for a script; and whether the new graphics join an existing archive or one of Gauntlet's
own.

The two island tests that assert the island as it was are edited: its events are the six Sparring Pokémon and the
Move Maestro, and the limits on what the island's scripts may do stay for the Sparring Pokémon's. A new test beside
them, on the built data, plays the Move Maestro's script along every way.

The scripts', the stages' and the data's documents are brought up to date with the Move Maestro, his script, the new
bottom screen and what adding the graphics taught.

This ticket ends with the user's look in the emulator. Tickets 03 to 05 wait for it, since four things are read from
code and not yet seen: that a new member of a graphics archive packs and loads, that a bottom screen of the field
has room for what this menu needs, that the screen takes input while a script waits, and that the bottom screen
comes back clean.

**Blocked by:** 01 (the mock-ups).

**Status:** resolved

Criteria marked "(from the code)" are what the code and the built data say; nobody has run the ROM for them yet,
since the user waived the look in the emulator for this ticket (see the comments).

- [x] The Move Maestro stands two tiles to the left of the start with Alder's sprite, facing the start, and the six
      Sparring Pokémon are where they were and fight as before. (Built events checked by the tests; fighting from
      the code.)
- [x] Talking to him turns him to the player and shows his first line. (From the code.)
- [x] The bottom screen fades to the Fire background, as approved, drifting upward with no seam, flicker or
      wrong-coloured tile. (From the code: the approved files, byte for byte; not seen.)
- [x] The top screen shows the island with no message box while the screen is open. (From the code.)
- [x] The player cannot walk or open the field menu while the screen is open. (From the code: the script's event
      runs until the screen closes.)
- [x] B closes it with the cancel sound; the bottom screen fades back to what it showed before, and he says his
      second line. (From the code.)
- [x] Opening and closing it ten times in a row leaves no slowdown and no leftover graphics on either screen. (From
      the code: everything the screen allocates is freed, and its layers are released with their offsets reset.)
- [x] A Sparring Pokémon can be fought right after, and saving on the island, resetting and continuing works. (From
      the code: nothing of the save is touched.)
- [x] The new test passes: a seventh NPC with Alder's sprite; his script shows a message, changes the bottom screen
      to the Move Maestro's, returns it and shows a second message, in that order; it starts no battle, gives no
      item and no Pokémon, sets no flag and no saved work, and changes no map.
- [x] The two edited island tests pass, and the tests that play a new game and Debug mode's own pass unedited.
- [x] Every vanilla bottom screen keeps its number, and the save screen opens from the menu as before. (Numbers in
      the enum; the save report's index 0 is tested; opening it from the code.)
- [x] The build passes its stage check and its reachability check with no compiler warnings, and the changed C
      passes the style check and clang-format.
- [x] The documents describe the Move Maestro, the new bottom screen and how a new graphic is added.
- [ ] The user has looked at it in the emulator. (Waived by the user for this ticket; pending.)

## Comments

**2026-12-08, the implementer.** Built in `move-maestro-prototype-02`. The user waived the emulator look for this
ticket and asked for the work to go straight on, so nothing here has been seen running; the checklist above says
which criteria come from the code alone.

What was built:

- The Move Maestro is a seventh NPC of `res/field/events/debug_island.json` (id 6, `OBJ_CODE_ALDER`, (14, 20),
  `DIR_RIGHT`, still, no flag) running `GauntletDebugIsland_Npc_MoveMaestro` in `gauntlet_debug_island.s`, with his two
  lines in `gauntlet_debug_island.txt`. The first line is broken in two ("Let me show you what" / "a move can
  become.") to fit the box.
- His screen is `FIELD_SUBSCREEN_ID_GAUNTLET_MOVE_MAESTRO` (13), the last of the field's bottom-screen table, so
  `FIELD_SUBSCREEN_ID_COUNT` becomes 14; `FIELD_SUBSCREEN_ID_NONE`, the no-screen value FieldSubscreen_Create passes,
  stays 14, which is still no screen. `SCRIPTED_SUBSCREEN_LUT` gains it as index 1
  (`SCRIPTED_SUBSCREEN_GAUNTLET_MOVE_MAESTRO`, `constants/gauntlet_move_maestro.h`).
- `src/gauntlet/gauntlet_move_maestro_screen.c` (header in `include/gauntlet/`) is the screen, in overlay 36 with the
  table. `menu_subscreen.c` calls it through three static callbacks and one exported
  `FieldSubscreen_GauntletMoveMaestro_IsOpen`, all marked as Gauntlet's, since its struct is private to that file.

Decided here:

- **How the script waits:** in the existing `FieldSubscreenChange`'s event, `EventFieldSubscreenChange_Callback`, one
  hook makes its wait step also wait while `FieldSubscreen_GauntletMoveMaestro_IsOpen`. No new script command, no
  Gauntlet event, nothing in the save; the same event serves `FieldSubscreenReturn`, which is unaffected since the
  screen is closed by then.
- **Input:** the screen ignores the `active` the table passes (FALSE while the script runs) and reads the buttons only
  when the table's state is idle, so not during the fade in; during the fade out the table does not call it.
- **The archive:** the field menu's, `ARCID_FIELD_MENU`, members 43 to 50, named by the new
  `generated/narc_field_menu.txt` (so the files are `res/graphics/field_menu/gauntlet_move_maestro_*` and the C uses
  `NARC_FIELD_MENU_GAUNTLET_MOVE_MAESTRO_*`). A Gauntlet archive of its own would need a new ROM file and an entry in
  the game's archive table. `move_maestro_art.py` now writes there; the files are byte for byte ticket 01's.
  `panels.json`, which is no member, stays at `res/gauntlet/move_maestro/panels.json`.
- **VRAM:** the field gives the sub engine 32 KB of BG VRAM (VRAM H, `FIELD_MAP_VRAM_CONFIG` in `map.c`) and 16 KB of
  OBJ VRAM (VRAM I). The screen sets up all four layers now, though only BG2 is enabled: BG0 text, chars at 0x4000
  (16 KB, 512 tiles), screen 0x3800; BG1 panels, BG2 background and BG3 previous background share chars at 0x0000
  (8 KB, 256 tiles: panels from tile 0, background from tile 32, previous background from tile 128), screens 0x3000,
  0x2800, 0x2000. Fire is 64 tiles as packed (55 unique), Water 16, panels 32.
- **Palettes:** sub BG bank 0 the screen's palette, bank 1 the background's (which the art's screens name); bank 2 is
  free for the previous background in the cross-fade.
- **Drift:** half a pixel per call of the screen's update (the field's frame), by setting BG2's offset from a counter
  in sixteenths of a pixel; Fire moves the view down (flames go up), Water across.
- **Placement in `delinks.txt`:** a zero-length entry beside `menu_subscreen.c` failed in dsd's link order (a cycle,
  then "mixed section order"), since the files around it lack a `.rodata` or share starts; it sits between
  `effect_funfest_sparkle.c` and `event_trainer_eye.c`, whose `.text`, `.rodata` and `.data` all meet.

Tests: `tools/gauntlet/test_move_maestro.py` (new, five tests on the built data); `test_sparring_pokemon.py` now
takes the island's NPCs other than the Move Maestro as the Sparring Pokémon and says six and the Move Maestro;
`test_debug_mode.py`'s island test is renamed and its comment says so; `test_move_maestro_art.py` follows the files'
new place and checks that every member is named. `.venv/bin/python -m unittest discover -s tools/gauntlet -t .`:
261 tests, OK, 5 skipped (the scenes' tests for a build with `--skip-recruitment-scene`).
