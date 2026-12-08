# 04: Comparing Move variants

**What to build:** The menu's second step, with the buttons. A on a move opens its list of Move variants, each row
named by its kind, with the cursor on the first: Power, Effect, Priority and User effect for Flamethrower, and Power,
Priority and User effect for Surf, which has no Effect variant since it has no side effect to raise. The move's name
stays at the top and the background stays the move's.

The panel now shows the Base move against the highlighted Move variant, and changes as the cursor moves. A row that
the Move variant changes reads as the Base move's value, an arrow and the Move variant's value, the new value green
when the change is better for the player and red when it is worse; a row that did not change shows one value in the
normal colour. More power, more accuracy, more PP, a higher priority and a higher chance of a condition on the
target are better. A Move variant's effect on the user is a line of its own, red for something taken ("User loses
10% HP") and green for something given ("User heals 10% HP"). Each Move variant shows a description of its own and
its price in Heart Scales, with the Heart Scale's item icon if that loads as the other icons do and as text if not.

A on a Move variant plays the confirm sound and changes nothing. B returns to the list of moves with the cursor on
the move it left, from where B closes the menu.

One table of Gauntlet's lists, for each move on offer, its Move variants: the kind, the values it changes, what it
does to the user, its description and its price. A value it does not name is the Base move's. The seven examples and
their prices are the spec's table. Comparing is kept apart from drawing: from a Base move and a Move variant, one
function says for each row whether it is unchanged, better or worse, and the screen only draws what that says. A new
test compiles Gauntlet's C for the host, as Debug mode's tests do, and runs that function on the seven examples with
the two moves' real values.

The spec has the decisions (`.scratch/move-maestro-prototype/spec.md`). The kinds' names and the Move variants'
descriptions are lines of the island's text bank.

**Blocked by:** 03 (choosing a move).

**Status:** resolved

Criteria marked "(from the code)" are what the code, the tests and the built data say; nobody has run the ROM for them,
since the user waived the look in the emulator and asked for the work to go straight on (see the comments).

- [x] A on Flamethrower lists Power, Effect, Priority and User effect; A on Surf lists Power, Priority and User
      effect. (The lists tested on the host; the drawing from the code.)
- [x] On each of the seven, the changed rows read before, arrow and after with the values of the spec's table, and
      every other row shows one value in the normal colour. (The values and which rows change tested on the host; the
      drawing from the code.)
- [x] Green and red are as the trade deserves: on Flamethrower's Power variant, power is green and accuracy red; on
      its Effect variant, power is red and the burn's chance green; on a Priority variant, power is red and priority
      green. (The verdicts tested on the host; the colours from the code, the screen palette's green and red.)
- [x] Flamethrower's User effect shows a red line for the HP lost, and Surf's a green line for the HP healed. (The
      verdicts tested; the lines from the code.)
- [x] Each Move variant shows its own description and its price. (The descriptions tested against the mock-ups'
      words, the prices against the spec; the Heart Scale's icon from the code.)
- [x] The move's name stays at the top, and the background does not change while its Move variants are shown. (From
      the code: step two never calls the background's change.)
- [x] A on a Move variant plays the confirm sound and changes nothing in the party, the bag or the save. (From the
      code: it plays `SEQ_SE_DECIDE1` and returns; nothing of the save is reached from the screen.)
- [x] B returns to the list of moves with the cursor on the move it left, and B there closes the menu. (From the code.)
- [x] The screen matches the approved mock-ups of a comparison. (The price panel's layout constants and the Move
      variants' words tested against the mock-ups' as step one's were; not seen.)
- [x] The new test passes: for each example, the rows called unchanged, better and worse are the spec's; every Move
      variant changes at least one row; Surf has three Move variants and Flamethrower four.
- [x] A battle against a Sparring Pokémon after using the menu plays as before: no move's data or behaviour changed.
      (From the code: the menu only reads the move data, and the Move variants live in Gauntlet's table alone.)
- [x] The earlier tests still pass, and the build has no compiler warnings and passes both of its checks.

## Comments

**2026-12-08, the implementer.** Built in `move-maestro-prototype-04`. The user waived the emulator look and asked for
the work to go straight on, so nothing here has been seen running; the checklist says which criteria come from the
code alone.

What was built:

- `gauntlet_move_maestro.c`: `sVariants`, the one table of Move variants, and `GauntletMoveMaestro_CompareVariant`, the
  comparison apart from drawing, with `GauntletMoveMaestro_GetVariantCount`/`_GetVariant`. The header gains the kinds,
  the rows (`GAUNTLET_MOVE_MAESTRO_ROW_*`, which the screen now uses in place of its own enum, plus the user effect),
  the verdicts and `userHp` in the move data (0 for every Base move).
- `gauntlet_move_maestro_screen.c`: a `step`; `ShowStep` redraws the list's frame for its rows (clearing what the other
  step left), the price panel in step two, the list's words, the panel, the icons each step has, and recreates the
  cursor; `DrawPanel` draws step one's Base move or step two's comparison; the Heart Scale's icon is a seventh sprite.
- The island's text bank: the kinds' names, `{0}%`, the arrow, "Price", `×{0}`, the two user effects and the seven
  descriptions of the mock-ups.
- `test_move_maestro_menu.py`: `ComparingMoveVariants` (12 tests) and a check of the price panel's constants and the
  Move variants' words against the mock-ups.

Decided here:

- **The table has no pointers:** one flat `sVariants`, each row naming its move, in the order the menu lists them, so the
  file keeps only `.text` and `.rodata` and its delinks entry stays as it was. `sOffers` still says which moves are on
  offer and in what order.
- **A Move variant names what it changes by bits** (`changes`), since priority can be negative and a sentinel value would
  be one more rule to remember; a number it does not name is the Base move's, read from the move data.
- **What the comparison decides beyond the spec:** a move that never misses (accuracy 0 or above 100) counts as better
  than any chance; a chance given to a move that inflicts nothing is ignored; the target and the condition are never
  changed by a Move variant, so their rows are always unchanged.
- **The effect row's new value is its chance alone** ("Burn 10% → 50%"), as the mock-ups draw it.
- **Touch already chooses:** `CursorMove_Update` returns a touched row as it returns A's, so a touch on a move opens its
  Move variants and a touch on a Move variant highlights it and plays the confirm sound, which is the spec's rule for
  touch. Ticket 05 is left the Back button and checking it.
- **A move with no Move variants:** A does nothing on it, silently, since what it should show is not decided; no move on
  offer has none.
- **The price's icon** is the Heart Scale's own, loaded as the battle bag loads an item's (chars and palette from
  `ARCID_ITEMGRA` by `GetItemGraphicsDataID`, cells from `PML_ItemGetIconCellDataID`), so no fallback to text was
  written; its palette goes to the sub engine's fourth OBJ palette, after the type icons' three.
- **VRAM:** the price window is (1, 14, 11, 2), 22 tiles, which brings the text's windows to 581 of 608; 27 are left.
  OBJ VRAM gains the item icon's 16 tiles.

Tests: `.venv/bin/python -m unittest discover -s tools/gauntlet -t .`: 282 tests, OK, 5 skipped (the scenes' tests for
a build with `--skip-recruitment-scene`). `compile_all.py --version b2_us`: 1800 of 1800, no warnings. check_style and
clang-format clean.

Unverified, first to look at in the emulator: the Heart Scale's cell is assumed centred on its position like the type
icons', and the item icon archive's one cell file is assumed to suit the field's sub OBJ mapping; the arrow and the
`×` are assumed to print, since the font has them and the text tool writes a character's code as it is.
