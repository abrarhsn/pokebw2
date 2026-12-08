# 05: Touch, and the prototype as a whole

**What to build:** Touch, then the prototype's last pass. Touching a row is the same as moving the cursor to it and
pressing A: touching a move opens its Move variants, and touching a Move variant shows its comparison and plays the
confirm sound. The on-screen Back button does what B does in both steps: it goes from the Move variants back to the
list of moves, and from the list of moves it closes the menu. The cursor and the touch rectangles are driven
together by the game's own helper, so the buttons keep working exactly as tickets 03 and 04 left them, and a touch
during a fade does nothing.

Then the prototype as a whole. The code is reviewed against the branch's code rules and the review's findings are
fixed. The scripts', the stages' and the data's documents are brought up to date with the finished menu. A ROM built
for players is checked: the Move Maestro stays in it with the island, out of reach, and nothing leads to him.

This ticket ends with the user's run of the spec's emulator checklist of 19 points
(`.scratch/move-maestro-prototype/spec.md`), which is the judgement the prototype was built for. What the user asks
to change after it is either fixed here, when it is the screen not matching what was approved, or noted on the spec
for what comes after the prototype. The spec's status is the user's to change.

**Blocked by:** 04 (comparing Move variants).

**Status:** resolved

- [x] Touching a move opens its Move variants, and touching a Move variant shows its comparison with the confirm
      sound. (From the code: `CursorMove_Update` returns a touched row as A's result, after the touch callback has
      highlighted it.)
- [x] The Back button goes from the Move variants to the list of moves with the cursor on the move it left, and from
      the list of moves closes the menu. (From the code.)
- [x] The D-pad, A and B work as before, and buttons and touch can be mixed freely. (From the code: one cursor serves
      both, and the Back button's position has no D-pad links.)
- [x] A touch or a press while the screen fades in or out does nothing. (From the code: the bottom-screen table passes
      `acceptsInput` only when idle and does not update the screen while it fades out, and a closed screen ignores
      input.)
- [x] The code review's findings are fixed, and the changed C passes the style check and clang-format. (See the
      review's Comments entry.)
- [x] The documents describe the menu as built: the Move Maestro, his script, the bottom screen, the table of Move
      variants and the new graphics. (`docs/scripts.md`, `docs/stages.md`, `docs/data.md`.)
- [x] A ROM built with the option for players has no way to the Move Maestro. (See the Comments.)
- [x] Every automated test of the prototype and of Debug mode passes, and the three tests that play a new game pass
      unedited.
- [x] The build has no compiler warnings in any file and passes its stage check and its reachability check.
- [ ] The user has run the spec's emulator checklist, and each of its 19 points is ticked or has a note. (Pending: the
      user waived the emulator looks while the prototype was built.)

## Comments

**2026-12-08, the implementer.** Built in `move-maestro-prototype-05`. The user waived the emulator looks, so nothing
here has been seen running; the checklist says which criteria come from the code alone. The code review is the
orchestrator's, run after this, so its criterion stays open, and the spec's emulator checklist is left for the user.

What was built:

- Touch on the rows was already there from ticket 03 and is unchanged: the game's `CursorMove_Touch` calls the touch
  callback, which highlights the row as a move of the cursor would, and returns the row, which `Update` treats as A.
- The Back button is one more position of the `CursorMove`, after the list's rows (the positions array grows to
  `MOVE_MAESTRO_MAX_ROWS + 2`), its rectangle the button's tiles (`MOVE_MAESTRO_BACK_*`) and all four links
  `CURSOR_MOVE_NO_LINK`, so the D-pad never lands on it. The touch callback highlights nothing for it, and `Update`
  treats it as B in one branch: the cancel sound, then back to the moves from the Move variants (the cursor recreated on
  the move it left) or the screen closed from the moves. The cursor's position is left on the button only when the
  screen closes, after which it takes no input.
- Fades: nothing new was needed. `menu_subscreen.c` calls the screen with `acceptsInput` only in its idle state (false
  while the new screen fades in) and does not call it at all while it fades out, and a closed screen returns before
  reading input. `GFL_HIDGetTouchPressedRect` takes a new touch only, so a touch held through the fade-in does nothing
  after it.
- `docs/scripts.md` now says touch and the Back button where it describes A and B; `docs/stages.md` and
  `docs/data.md` already described the island, the Move Maestro and the new graphics as built.

Decisions:

- No new automated test for touch or the Back button. The spec's three agreed seams leave the screen's look and input
  to the user's checklist (point 14), the Back button's tiles are already checked against the mock-ups, and testing
  the input would mean either stubbing the whole screen for the host or pulling its decisions out into a function only
  for a test.
- The Back button shares B's branch of `Update` rather than a function of its own, since the two are the same
  condition.

The build for players: `python3 configure.py --no-debug-mode && ninja` built with its stage and reachability checks,
and `test_no_debug_mode`, `test_reachability_check`, `test_move_maestro` and `test_debug_mode` passed on it. The way to
the Move Maestro is the island alone: the only `FieldSubscreenChange` of his screen
(`SCRIPTED_SUBSCREEN_GAUNTLET_MOVE_MAESTRO`) is his own entry in `gauntlet_debug_island.s`, which `test_move_maestro`
checks, the island is on the reachability check's out-of-reach list with nothing leading to it, and
`test_no_debug_mode` checks that the players' intro never asks the question that leads to Debug mode and so to the
island. The build was then configured back to the default; there, `ninja`, `compile_all.py --version b2_us`
(1800 of 1800, no warnings) and the 282 tests of `tools/gauntlet` (5 skipped, as before) pass, and the changed C passes
`check_style.py` and clang-format.

Unverified (emulator first): the Back button's touch rectangle against the drawn button, and everything ticket 04
listed.

**2026-12-08, the code review.** Fixed in `move-maestro-prototype-review`:

- `FillPanel`'s comment spoke of a `flips` parameter it doesn't have; it now says the flips are `MOVE_MAESTRO_HFLIP`
  and `MOVE_MAESTRO_VFLIP` OR'd into its tile.
- The rule that a move of accuracy 0 or above 100 never misses was written twice, with a `MOVE_MAESTRO_MAX_ACCURACY` in
  each of `gauntlet_move_maestro.c` and the screen. It is now `GauntletMoveMaestro_NeverMisses`, declared in
  `gauntlet_move_maestro.h` and used by the comparison and the panel, with a host test in `test_move_maestro_menu`.
- `FIELD_SUBSCREEN_ID_NONE` was the literal 14, which the Move Maestro's screen had made equal to
  `FIELD_SUBSCREEN_ID_COUNT`, itself the "no forced screen" of `FieldSubscreen_GetOverrideScreen`. It is now
  `FIELD_SUBSCREEN_ID_COUNT + 1` under a Gauntlet comment, and the enum points to it. Nothing changes in behaviour: the
  screens' inits compare the previous screen only with real screens, and nothing compares a previous screen with
  `FIELD_SUBSCREEN_ID_COUNT`.
- The mock-ups drew the description's lines 15 pixels apart, but the screen prints it in one call, and the game's
  renderer moves 16 pixels at a newline. The mock-up now uses 16, with a test that reads the renderer's value and one
  that every mock-up's last line stays above the panel's bottom border (lowest ink at y 186, the border from y 188).
- The file-local names without the Gauntlet prefix (`MOVE_MAESTRO_*`, `MoveMaestroWindow`) stay: neither
  `docs/code-standards.md` nor `docs/code-organization.md` asks for a prefix on a file's own names.

Accepted as they are: `MoveMaestroOffer` as a one-field struct, the layout's values in the C, the mock-up and
`panels.json` (cross-checked by tests), the mock-up restating the Move variants (tested), the sound before his first
line, `GFL_NetSetIconScreen(FALSE)` as vanilla's `menu.c` has it, and the Gauntlet functions declared in
`menu_subscreen.h`.

After the fixes, `ninja` and `compile_all.py --version b2_us` (1800 of 1800, no warnings) pass, the changed C passes
`check_style.py` and clang-format, and the 285 tests of `tools/gauntlet` pass (5 skipped, as before).

**2026-12-08, the user's run in melonDS.** The user ran the menu and said it looks good, with two changes:

1. The Back button was too big and stuck out of the header. It is now a 28 by 16 plate, as high as a type icon and
   level with the header's icons, inside the header's three tiles (4 by 3 tiles at (27, 0) on the panels' layer, the
   plate drawn 2 pixels in and 4 down), with a smaller arrow. Its touch rectangle is the plate itself
   (`MOVE_MAESTRO_BACK_PLATE_*`, the `plate` of `panels.json`), not its tiles, and it still does what B does.
2. Step one is the moves alone. It showed the highlighted Base move's full panel beside a list of rows; it now shows
   the title "Choose a move." and a card a move, in the style of the game's own move buttons and in the move's type's
   colours, each holding only the move's name, its type icon and its category icon. The cards are two to a row, up to
   eight (`MOVE_MAESTRO_MAX_CARDS`), so more moves fit; the D-pad moves across a row and up and down a column. The
   panel, the header's name and icons, the description and the price are step two's alone, as before, and B or Back
   there returns to the cards with the cursor on the move it left. The background still follows the highlighted move,
   with the cross-fade.

How: the mock-ups came first (`move_maestro_art.py`, `move_maestro_mockup.py`, rendered to
`.claude/move-maestro-notes/mockups-v2/`, with an `alt_eight_moves` mock-up of eight cards). A card's colours are
indices 5 to 10 of its type's background palette, so the cards need no new archive member: the screen loads each
offered move's type's palette to a sub BG palette bank from 3, and the cards' eleven tiles, which share `panels.png`,
draw in it. The cursor's card has its own tiles, an orange border with a yellow ring inside it, after a first try with
the card's border alone in orange was too faint on the fire cards. The panels' tiles are now 29 of the 32 before the
backgrounds'. The text windows are made for each step, since step two's take 581 of the 608 tiles: step one has the
header's and one per card's name (120 tiles for two cards). The game's description of a Base move is no longer shown
anywhere, so the move descriptions' text bank is no longer loaded; the spec's story 42 says so.

Tests: the mock-up's tests check that step one's text and panels lie only in the header and the cards, that each card
holds its move's two icons and no other sprite shows, that the cards take their types' colours, that every name fits
its card and that eight cards fit; the art's, that the Back button's plate is exactly its drawn pixels and no taller
than an icon inside the header, that the cards' colours are in the types' palettes and the name reads on them
(contrast at least 4.5), and that the panels' tiles fit before the backgrounds'; and the screen's, that the C's card
layout, title, tiles, Back button entries and touch rectangle are the mock-ups' and the art's. The spec's two steps,
the panel, the layout sketches, stories 18 to 20 and checklist points 4 to 6 describe the new step one, and so does
`docs/scripts.md`. Not yet seen in the emulator.
