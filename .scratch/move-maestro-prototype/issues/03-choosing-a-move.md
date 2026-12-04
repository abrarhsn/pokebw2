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

**Status:** ready-for-agent

- [ ] The menu opens on a list of Flamethrower and Surf, each with its name and type icon, the cursor on
      Flamethrower.
- [ ] The panel shows Flamethrower's name, type icon, category icon, 95 power, 100 accuracy, 15 PP, priority 0, one
      target, a 10% burn and the game's description.
- [ ] On Surf the panel shows Surf's data, all adjacent as its target, no side effect, and the game's description.
- [ ] The D-pad moves the cursor with the game's sound, and input is ignored while the screen fades in or out.
- [ ] The background is Fire's on Flamethrower and Water's on Surf, each drifting its own way, and the change between
      them is as approved.
- [ ] The screen matches the approved mock-ups of the list of moves: layout, panels, cursor, colours.
- [ ] All text is readable over both backgrounds at every moment of their drift.
- [ ] B closes the menu as before, and it still comes back clean after ten openings.
- [ ] The values on screen are read from the game's move data, not written in Gauntlet's tables.
- [ ] The tests of ticket 02 still pass, and the build has no compiler warnings and passes both of its checks.
