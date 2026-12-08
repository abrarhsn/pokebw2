# 01: The mock-ups

**What to build:** Images of the Move Maestro's whole bottom screen, at the DS's size, for the user to approve or
redirect before anything of the menu is built into the game. Four states at least: the list of moves with the cursor
on Flamethrower, the same with the cursor on Surf, and a Move variant of each compared against its Base move, with a
row in green and a row in red among them and one of the two user effects shown.

The images are made of what the ROM will hold: the game's real font and its real type and category icons, and the new
art drawn for this screen. The new art is the Fire background (flame tongues) and the Water background (wave crests),
each a motif in three or four shades of the type's colour that repeats without a seam in the direction it will drift,
and the panels, the list rows, the cursor and the Back button in the style of Black 2's own menus. The red and the
green are colours of this screen's own palette, chosen against the panel's colour.

The images respect the DS's limits, so that what is approved can be built: tiles of 8 by 8 pixels, palettes of 16
colours, and one blend between layers for the whole screen. That last limit means see-through panels and a
cross-fade between two backgrounds cannot both be had as drawn; if the mock-ups use see-through panels, this ticket
says so to the user, since the change of type then becomes instant or a fade of the background's colours through
dark.

The spec has the decisions and the starting layout (`.scratch/move-maestro-prototype/spec.md`). The layout's pixels
are settled here: where the header, the list, the panel, the description, the price and the Back button go, and
whether the game's three-line descriptions fit the width they are given. If they do not, the description's window
gives way, not the game's text.

This ticket ends with the user's approval. The approved tiles and palettes are kept in the repository in the form
the build will pack, so that tickets 02 to 04 build what was approved and draw nothing twice. No C, no script and no
event of the menu is written here.

**Blocked by:** None (can start immediately).

**Status:** resolved

- [x] There is an image of the list of moves on Flamethrower, over the Fire background, with the Base move's full
      data in the panel.
- [x] There is an image of the list of moves on Surf, over the Water background, with "All adjacent" as its target
      and no side effect.
- [x] There is an image of a Move variant of each move against its Base move, with changed rows as before, arrow and
      after, a green value and a red value among them, a user effect line, a description and a price.
- [x] Every image is 256 by 192 pixels and uses the game's font and its type and category icons.
- [x] The backgrounds repeat without a seam in the direction they will drift, and the text is readable over them.
- [x] The red and the green are easy to tell apart, in brightness as well as hue.
- [x] The art fits tiles of 8 by 8 pixels and palettes of 16 colours, and the layers and the blend it needs are said.
- [x] The Back button, the cursor and the price have their place, and the game's descriptions of both moves fit.
- [x] The user has approved the look, and what they asked to change is changed.
- [x] The approved tiles and palettes are in the repository, ready for the build to pack.

## Comments

- 2026-12-08: built. Mock-ups rendered by `tools/gauntlet/move_maestro_mockup.py` from the art in `res/gauntlet/move_maestro/`; opaque panels, so the change of type is a cross-fade. The user approved the look ("it's a fine go").
