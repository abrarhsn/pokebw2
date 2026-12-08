# The Move Maestro's prototype: his menu on the Debug island

Status: ready-for-agent

Agreed with the user on 2026-12-04, in a grilling session of 17 questions. Terms are those of `GLOSSARY.md`, where
**Move Maestro**, **Base move**, **Move variant** and **Trainer variant** were added in the same session. Its five
tickets are in `issues/`, written the same day and approved by the user; all five are built and reviewed. The user
ran the menu in melonDS on 2026-12-08 and asked for two changes, now made (ticket 05's Comments): a smaller Back button,
and a step one of move cards alone. The emulator checklist below awaits a run of the changed menu.

## Problem Statement

The Move Maestro is the centre of how Pokémon get stronger in Gauntlet: Heart Scales buy a strong move from him, and
the Move variant is chosen as the move is learned. All of it exists only as a few lines of `BRAINSTORM.md`. Nobody has
seen what choosing a Move variant looks like, whether a trade such as "more power for less accuracy" reads at a
glance, or how much of a move's data fits on one screen of a DS.

The designer cannot judge any of that from a table in a document. The vanilla move relearner is the nearest thing the
game has, and it shows one move at a time with no comparison, no variants and no look of Gauntlet's own. Until the
screen exists in the game, every decision about Move variants (how many per move, which numbers change, what a price
looks like beside them) is made blind.

## Solution

A prototype of the Move Maestro stands on the Debug island, with Alder's sprite as a stand-in. Talking to him opens
his menu on the bottom screen, while the top screen keeps showing the island. The menu lists two moves, Flamethrower
and Surf. Choosing one opens its Move variants, and as the cursor moves over them a panel shows the Base move against
the Move variant: every number that changed reads as before and after, green where the change helps the player and
red where it hurts.

The screen has a look of its own. Its background takes the colour and a motif of the highlighted move's type, flames
for Fire and waves for Water, drifting slowly, and it changes as the cursor moves from one move to the other. The
panels, the rows and the cursor are drawn for this screen in the style of Black 2's menus, with the game's own fonts
and its real type and category icons.

Nothing on it does anything. No Pokémon is chosen, no move is taught, no Heart Scale is spent and no battle changes.
It is there to be looked at, in the emulator, by the designer.

## User Stories

The designer, meeting the Move Maestro:

1. As the designer, I want the Move Maestro to stand on the Debug island, so that his menu is a few presses from New
   Game.
2. As the designer, I want him to have Alder's field sprite, so that he is easy to tell from the Sparring Pokémon.
3. As the designer, I want the sprite to be a stand-in only, so that who the Move Maestro is in the story stays open.
4. As the designer, I want him two tiles to the left of where I start, facing my start, so that I see him at once and
   he is not in the row of Sparring Pokémon.
5. As the designer, I want him to turn to me when I talk to him, so that the interaction reads as talking to a person.
6. As the designer, I want him to say one line before the menu opens, so that the screen does not appear out of
   nothing.
7. As the designer, I want him to say one line after the menu closes, so that the interaction has an end.
8. As the designer, I want to talk to him again at once, any number of times, so that I can look at the screen as
   often as I need.
9. As the designer, I want the six Sparring Pokémon to work exactly as before, so that the island's first use is not
   disturbed.

The designer, with the menu open:

10. As the designer, I want the menu on the bottom screen, so that it is where the game's own touch menus are.
11. As the designer, I want the top screen to keep showing the island, me and the Move Maestro, so that the menu feels
    like part of the conversation and not another program.
12. As the designer, I want no message box left on the top screen while the menu is open, so that nothing competes
    with it.
13. As the designer, I want the bottom screen to fade to the menu and back, so that the change is as smooth as the
    game's own.
14. As the designer, I want the bottom screen to return to what it showed before, so that the menu leaves nothing
    behind.
15. As the designer, I want to be unable to walk, open the field menu or start anything else while the menu is open,
    so that only the menu takes my input.

The designer, choosing a move:

16. As the designer, I want the menu to open on a list of moves, so that the first choice is which move.
17. As the designer, I want the list to hold Flamethrower and Surf, so that I see one move with a side effect and one
    without, of two types.
18. As the designer, I want each move to be a card in the style of the game's own move buttons, showing its name, its
    type's icon and its category's icon, so that the list is readable at a glance.
19. As the designer, I want the cursor to start on the first move, so that a move is always highlighted and the
    background always has a type.
20. As the designer, I want the list of moves to show the moves and nothing else, with no numbers, description or
    panel, and a move's full data only once I have chosen it, so that choosing a move is uncluttered.
21. As the designer, I want A to open the highlighted move's Move variants, so that choosing a move leads to choosing
    how it is learned.
22. As the designer, I want B on the list of moves to close the menu, so that leaving costs one press.

The designer, comparing Move variants:

23. As the designer, I want a list of the move's Move variants, each named by its kind (Power, Effect, Priority, User
    effect), so that I learn the kinds by seeing them.
24. As the designer, I want Flamethrower to offer four Move variants and Surf three, so that I see lists of different
    lengths on the same screen.
25. As the designer, I want Surf to have no Effect variant, so that the screen shows what happens when a move has no
    side effect to raise.
26. As the designer, I want the panel to change as the cursor moves over each Move variant, so that comparing costs no
    presses.
27. As the designer, I want a number that changed to read as before, an arrow and after, so that I see both without
    remembering either.
28. As the designer, I want the new value green when the change helps me and red when it hurts me, so that I read a
    trade without doing arithmetic.
29. As the designer, I want a number that did not change shown once in the normal colour, so that only the changes
    draw my eye.
30. As the designer, I want a cost to the user, such as losing HP, shown in red, so that a penalty looks like one.
31. As the designer, I want a benefit to the user, such as healing, shown in green, so that a bonus looks like one.
32. As the designer, I want the move's name to stay at the top while I look at its Move variants, so that I never
    lose track of which move I am in.
33. As the designer, I want B to go back to the list of moves with the cursor on the move I came from, so that I can
    go on to the next move.
34. As the designer, I want A on a Move variant to play a sound and do nothing else, so that the press is
    acknowledged and nothing pretends to be taught.

The designer, reading the panel:

35. As the designer, I want to see the move's type as the game's own type icon, so that it looks like every other
    screen of the game.
36. As the designer, I want to see the move's category as the game's own category icon, so that physical, special and
    status look as they do in battle.
37. As the designer, I want to see power, accuracy and PP, so that the three numbers every player knows are there.
38. As the designer, I want to see priority, so that a Priority variant has a row to change.
39. As the designer, I want to see who the move hits, so that Surf's hitting every adjacent Pokémon is on the screen.
40. As the designer, I want to see the side effect with its chance, so that an Effect variant has a row to change.
41. As the designer, I want a move with no side effect to show that plainly, so that an empty row is not mistaken for
    a mistake.
42. As the designer, I want the Base move's description to be the game's own text, so that it is the description
    players already know. (Not shown since 2026-12-08, when step one lost its panel; see "The menu's two steps".)
43. As the designer, I want each Move variant to have a description of its own, so that I see how much text a variant
    needs.
44. As the designer, I want each Move variant to show a price in Heart Scales, so that the layout has room for a
    price before prices are decided.
45. As the designer, I want no Heart Scale balance, no "can't afford" state and no tiers, so that the prototype shows
    the comparison and nothing of the economy.
46. As the designer, I want the Base move's numbers to be read from the game's own move data, so that "before" is
    always what the game really does.

The designer, looking at the screen:

47. As the designer, I want the background to take the colour of the highlighted move's type, so that the screen says
    the type before I read anything.
48. As the designer, I want flames behind a Fire move, so that Fire looks like fire.
49. As the designer, I want waves behind a Water move, so that Water looks like water.
50. As the designer, I want the background to drift slowly, flames upward and waves sideways, so that the screen is
    alive without distracting.
51. As the designer, I want the background to change as the cursor moves from Flamethrower to Surf, so that the type
    always matches the move.
52. As the designer, I want that change to be a short fade and not a jump, so that it looks finished.
53. As the designer, I want the background to stay the move's while I look at its Move variants, so that the type
    never changes under a comparison.
54. As the designer, I want panels, rows and a cursor drawn for this screen, so that it does not look like a system
    message box.
55. As the designer, I want the text readable over the background at every moment of its drift, so that the look
    never costs legibility.
56. As the designer, I want the red and the green readable on the panel and different from each other in brightness
    as well as hue, so that the comparison reads on a small screen.
57. As the designer, I want the game's own fonts, so that the text matches the rest of the game.
58. As the designer, I want to see mock-up images of the screen before it is built into the game, so that I redirect
    the look when changing it is cheap.

The designer, using the controls:

59. As the designer, I want the D-pad to move the cursor, so that the menu works as every list in the game does.
60. As the designer, I want to touch a move's row to open its Move variants, so that the bottom screen works as a
    touch screen.
61. As the designer, I want to touch a Move variant's row to see its comparison, so that touch reaches everything the
    buttons do.
62. As the designer, I want a Back button on the screen, so that touch alone can go back and close.
63. As the designer, I want the game's own sounds for moving, confirming and cancelling, so that the menu sounds like
    the game.
64. As the designer, I want the cursor to stop at the ends of a list or wrap, whichever the game's own lists do, so
    that it behaves as expected.
65. As the designer, I want input ignored while the screen fades in or out, so that an early press does nothing odd.

The player, and the branch:

66. As a player of a release build, I want no way to the Move Maestro's prototype, so that an unfinished screen is not
    part of my game.
67. As the designer, I want the prototype to change nothing in the save, so that a Debug mode save is the same before
    and after looking at it.
68. As the designer, I want the prototype to change nothing about any move in battle, so that the Sparring Pokémon
    fight as before.
69. As the designer, I want the game's other bottom screens (the C-Gear, the save screen and the rest) to keep their
    numbers and behaviour, so that nothing vanilla moves.
70. As the designer, I want the Move Maestro's C in Gauntlet's own files with thin hooks in the game's, so that merges
    from `main` touch little.
71. As the designer, I want the example Move variants kept in one table, so that trying other numbers is one edit.
72. As the designer, I want adding a third move, or a third type's background, to be data and art and not new code
    paths, so that the prototype can grow into the real menu.
73. As the designer, I want the island's tests to say "six Sparring Pokémon and the Move Maestro", so that the tests
    describe the island as it is.
74. As the designer, I want the branch to build with no warnings and both of the build's checks to pass, as every
    change on the branch must.

## Implementation Decisions

How things run today, found while grilling:

- The field's bottom screen is one of a table of screens (the C-Gear, the save report, the dowsing screen and ten
  more), each with functions to start, update, draw and end it. Changing from one to another fades only the bottom
  screen. A screen's update runs every frame, during a script too, and is told whether an event is running.
- A script command changes the bottom screen to one of a list of scripted screens, and another returns it to the
  default. The list holds one screen today, the save report. A script that ends without returning the screen gets the
  default back on its own.
- The vanilla move relearner is a full-screen application in an overlay of its own: it fades the field out and takes
  both screens. Gauntlet has added no overlay, no application, no script command and no graphics archive member so
  far; its C lives in files of its own inside the game's existing modules.
- The game's script list menus and the Poké Mart draw on the top screen only.
- A move's type, category, power, accuracy, PP, priority, target, inflicted condition and its chance are all read by
  one function of the game. Move names and descriptions are text banks indexed by the move.
- Type icons and category icons are in the game's common menu archive and are shown as sprites; the move relearner
  shows them on the bottom screen.
- The game has one helper that drives a cursor from the D-pad and from touch rectangles together.
- Flamethrower is 95 power, 100 accuracy, 15 PP, priority 0, hits the selected target and burns 10% of the time. Surf
  is 95 power, 100 accuracy, 15 PP, priority 0, hits every adjacent Pokémon and inflicts nothing. Both are special.
- The Debug island's events hold the six Sparring Pokémon and nothing else, and two tests assert exactly that.
- Nothing in the repository can run the ROM headlessly or take a picture of it.

The Move Maestro on the island:

- **A seventh NPC of the island's events,** with Alder's field sprite, standing still at (14, 20), two tiles to the
  left of the player's start at (16, 20), facing right. He runs an entry of the island's Gauntlet script file.
- **The sprite is a stand-in.** `BRAINSTORM.md` is not changed, and nothing in the game or the documents says the Move
  Maestro is Alder.
- **His script:** he turns to the player and says "Let me show you what a move can become."; the message closes; the
  bottom screen changes to his menu; the script waits until the menu is closed; the bottom screen returns to what it
  was; he says "Come back when you've decided."; the script ends. Both lines are placeholders, in the island's text
  bank.
- **Nothing else happens in it:** no battle, no item, no Pokémon, no flag, no saved work, no change of map.

The menu as a bottom screen:

- **A new screen of the field's bottom-screen table,** added after the last so that every vanilla screen keeps its
  number, and a second entry in the list of scripted screens so that the existing script command reaches it. No new
  script command.
- **The top screen is the field's,** untouched: the menu owns the bottom screen's layers and sprites only, and gives
  them back when it ends.
- **The menu takes its own input** while the script that opened it is waiting, since the script is what keeps the
  player still.
- **Closing** is the menu's own: B on the list of moves, or the Back button there. The menu says it is closed, and
  the script goes on from there.
- **The Move Maestro's C is in Gauntlet's own files,** in the module that already holds the field's bottom screens,
  with thin hooks marked as Gauntlet's where the table and the scripted list are.

The menu's two steps:

- **Step one, the moves, and nothing else.** Under the title "Choose a move.", each move on offer is a card in the
  style of the game's own move buttons, in its type's colours, showing only the move's name, its type icon and its
  category icon: no PP, no power, no other number, no description and no panel. The cards are two to a row, up to
  eight, so more moves fit later. The cursor starts on the first, drawn as the card's orange border, and the D-pad
  moves it across a row and up and down a column. (Changed on 2026-12-08 from the user's run in the emulator: step
  one first showed a list of rows beside the highlighted Base move's full panel.)
- **Step two, the Move variants.** A opens the highlighted move's list of Move variants, each row named by its kind,
  with the cursor on the first. Only now do the move's name and icons take the header, and the panel shows the Base
  move against the highlighted Move variant.
- **Back.** B in step two returns to the cards with the cursor on the move it left. B in step one closes the menu. An
  on-screen Back button does the same as B in both steps: a small plate in the top right corner, as high as the
  header's icons and level with them, touched exactly where it is drawn.
- **A in step two** plays the confirm sound and changes nothing.
- **Touch.** Touching a row is the same as moving the cursor to it and pressing A. In step two that shows the row's
  comparison and plays the sound.
- **Sounds** are the game's own for moving the cursor, confirming and cancelling.

The panel:

- **It is step two's alone.** It shows the Base move against the highlighted Move variant; step one has no panel.
- **What it shows:** the move's name, its type icon and its category icon in the header, and rows for power,
  accuracy, PP, priority, target and effect, then the Move variant's description and its price in Heart Scales.
- **A row that the Move variant changes** reads as the Base move's value, an arrow, and the Move variant's value. The
  Move variant's value is green when the change is better for the player and red when it is worse. The Base move's
  value and the arrow are in the normal colour.
- **A row that did not change** shows one value in the normal colour.
- **What better means,** row by row: more power, more accuracy, more PP and a higher priority are better; a higher
  chance of a condition inflicted on the target is better; something taken from the user is worse and something given
  to the user is better.
- **The effect row** names the side effect and its chance ("Burn 10%"), or says there is none. A Move variant's user
  effect is a line of its own beside it ("User loses 10% HP", "User heals 10% HP"), coloured as a whole.
- **The target row** is "One target" or "All adjacent". No example changes it.
- **Type and category** are never changed by these examples, so they are the icons alone.
- **The description** is a hand-written line of Gauntlet's for each Move variant. The game's own description of a
  Base move was shown in step one's panel until that panel went, and is not shown now.
- **The price** is a placeholder number per Move variant, shown with the Heart Scale's item icon if that loads as the
  other icons do and as text if not. No balance is read, shown or checked.

The data:

- **A Base move's values are read from the game's move data** each time the panel is drawn, and its name and
  description from the game's text banks. Nothing about a Base move is written in Gauntlet's tables but which move it
  is.
- **One table of Gauntlet's lists the moves on offer,** and for each its Move variants. A Move variant holds its kind,
  the values it changes (power, accuracy, PP, priority, the condition's chance), what it does to the user, its
  description and its price. A value it does not name is the Base move's.
- **Comparing is kept apart from drawing:** from a Base move and a Move variant, one function says for each row
  whether it is unchanged, better or worse, and the screen only draws what that says.
- **The seven examples,** which are placeholders to exercise the screen and not balance decisions:

  | Move | Move variant | Power | Accuracy | Other | Price |
  | --- | --- | --- | --- | --- | --- |
  | Flamethrower | Power | 95 → 115 | 100 → 85 | | 3 |
  | Flamethrower | Effect | 95 → 70 | | burn 10% → 50% | 3 |
  | Flamethrower | Priority | 95 → 60 | | priority 0 → +1 | 4 |
  | Flamethrower | User effect | 95 → 110 | | user loses 10% HP | 4 |
  | Surf | Power | 95 → 115 | 100 → 85 | | 3 |
  | Surf | Priority | 95 → 60 | | priority 0 → +1 | 4 |
  | Surf | User effect | 95 → 80 | | user heals 10% HP | 4 |

- **Each move has its own list.** Surf has no Effect variant, since it has no side effect to raise.
- **The menu's own words** (the row labels, the kinds' names, the Move variants' descriptions, "All adjacent" and the
  rest) are lines of the island's text bank, not strings in C.

The look:

- **The background is a repeating motif per type,** in three or four shades of the type's colour: flame tongues for
  Fire, wave crests for Water. It is drawn as tiles that repeat without a seam in the direction it moves.
- **It drifts** by scrolling its layer a little each frame, flames upward and waves sideways. There is no
  frame-by-frame animation.
- **It follows the highlighted move in step one,** and stays that move's through step two.
- **The change of type** is a short cross-fade, about a quarter of a second. If the DS cannot do that together with
  the panels as the mock-ups have them, it is an instant change.
- **Only Fire and Water are drawn.** The art and the code take a type as their key, so a third type is a new motif and
  a new palette and nothing else.
- **The panels, the rows, the moves' cards, the cursor and the Back button are new art,** drawn for this screen in the
  style of Black 2's own menus. A card's colours are its type's, kept in the type's palette after its background's, so
  a third type's cards are its palette and nothing else. The fonts and the type and category icons are the game's.
- **The red and the green are colours of this screen's own palette,** chosen against the panel's colour, not the
  game's font palette's.
- **The layout,** which the mock-ups settle (`tools/gauntlet/move_maestro_mockup.py`; the second version, after the
  user's run in the emulator, rendered to `.claude/move-maestro-notes/mockups-v2/`). Step one, the cards, up to eight:

  ```
  ┌──────────────────────────────────────────┐
  │ Choose a move.                     [↩]   │
  │ ╔══════════════════╗ ┌──────────────────┐ │
  │ ║ Flamethrower     ║ │ Surf             │ │
  │ ║ [FIRE] [SPECIAL] ║ │ [WATER] [SPECIAL]│ │
  │ ╚══════════════════╝ └──────────────────┘ │
  │   (room for three more rows of two)      │
  └──────────────────────────────────────────┘
  ```

  Step two, a move's Move variants:

  ```
  ┌──────────────────────────────────────────┐
  │ Flamethrower      [FIRE] [SPECIAL]  [↩]  │
  │ ┌─────────────┐ ┌──────────────────────┐ │
  │ │▶Power       │ │ Power      95 → 115  │ │
  │ │ Effect      │ │ Accuracy  100 →  85  │ │
  │ │ Priority    │ │ PP         15        │ │
  │ │ User effect │ │ Priority    0        │ │
  │ └─────────────┘ │ Target   One target  │ │
  │  Price  3       │ Effect   Burn 10%    │ │
  │                 └──────────────────────┘ │
  │ A description of up to three lines.      │
  └──────────────────────────────────────────┘
  ```

- **The new graphics are new members of a graphics archive,** packed by the build from files in the repository, as
  the data's documentation describes for a new member. Whether they join an existing archive or one of Gauntlet's own
  is for the work to settle; nothing else in this spec depends on it.

The mock-ups come first:

- **Before any C or data of the menu is written,** images of the whole bottom screen at the DS's size are made for
  the user: step one on Flamethrower, step one on Surf, and step two on a Move variant of each, with a row in green
  and a row in red among them. They use the game's real font and icons and the new art.
- **The user approves or redirects the look from those.** What is approved is what is built: the same tiles and
  palettes go into the ROM.
- **The mock-ups respect the DS's limits,** so that what is approved can be built: tiles of 8 by 8 pixels, palettes of
  16 colours, and one blend between layers for the whole screen.

The build and the documents:

- **A release build** keeps the Move Maestro in the ROM, out of reach with the island, as it keeps the Sparring
  Pokémon.
- **The scripts' and the stages' documentation** gain the Move Maestro, his script and the new bottom screen, and the
  data's documentation gains whatever adding the new graphics taught.
- **No ADR.** Nothing here is hard to reverse: the screen is one row of a table and one NPC.

## Testing Decisions

A good test here checks what the designer can observe and a script can see: that the Move Maestro is on the island,
that talking to him opens his menu and comes back from it, that it costs and changes nothing, and that each example
is coloured as its trade deserves. It does not check which layer holds the panels, how the table of Move variants is
laid out, or which tiles the background uses. How the screen looks cannot be tested by any script in this repository,
and is judged by the user.

Three seams, all of which exist, agreed with the user:

- **The built data, automated,** in a new test beside the Sparring Pokémon's, in its style: it needs a build and
  skips without one. It reads the island's built events and plays the Move Maestro's built script along every way,
  and checks: that the island has a seventh NPC with Alder's sprite, apart from the six Sparring Pokémon; that his
  script shows a message, changes the bottom screen to the Move Maestro's, returns it, and shows a second message, in
  that order; and that it starts no battle, gives no item and no Pokémon, sets no flag and no saved work, and changes
  no map.
- **Gauntlet's C compiled for the host,** as Debug mode's tests compile it, against stubs of the game's functions:
  the function that compares a Base move with a Move variant is run on the seven examples with the two moves' real
  values, and the test checks which rows it calls unchanged, better and worse (for Flamethrower's Power variant:
  power better, accuracy worse, the rest unchanged), that every Move variant changes at least one row, and that Surf
  has three Move variants and Flamethrower four. This check was added while writing the spec; the user agreed to the
  first and the third seam and to "one new test".
- **The built ROM, by hand,** through `./melon-run.sh` at a new game in Debug mode. The checklist:
  1. The Move Maestro stands two tiles to the left of the start with Alder's sprite, and the six Sparring Pokémon are
     where they were.
  2. Talking to him turns him to the player and shows his first line.
  3. The bottom screen fades to the menu; the top screen still shows the island with no message box.
  4. The menu opens on "Choose a move." and two cards, Flamethrower's and Surf's, with the cursor on Flamethrower and a
     Fire background of flames, drifting upward, with no seam, flicker or wrong-coloured tile.
  5. Each card shows only its move's name, its type icon and its category icon, in its type's colours (Flamethrower's
     orange, Surf's blue); no number, description or panel is on the screen. The Back button is a small plate in the
     top right corner, level with the header and no taller than an icon.
  6. Moving to Surf moves the cursor's orange border to its card and fades the background to Water with waves,
     drifting sideways. A on a move shows its data for the first time, in step two: its name and icons in the header,
     95 power, 100 accuracy, 15 PP, priority 0, the target (one target, or all adjacent for Surf) and the side effect
     (a 10% burn, or none for Surf).
  7. A on Flamethrower lists Power, Effect, Priority and User effect; A on Surf lists Power, Priority and User
     effect.
  8. On each of the seven, the changed rows read before, arrow, after, with green and red as the table of examples
     says, and every other row shows one value in the normal colour.
  9. The user effects read as one red line (loses 10% HP) and one green line (heals 10% HP).
  10. Each Move variant shows its description and its price.
  11. All text is readable over the background at every moment of its drift, and the red and the green are easy to
      tell apart.
  12. The D-pad moves the cursor with the game's sound; A on a Move variant plays the confirm sound and changes
      nothing.
  13. B goes from the Move variants to the moves with the cursor on the move it left; B on the moves closes the menu.
  14. Touching a move opens its Move variants; touching a Move variant shows its comparison; the Back button goes
      back and closes.
  15. Closing fades the bottom screen back to what it showed before, and he says his second line.
  16. The player cannot walk or open the field menu while the menu is open, and can do both after it.
  17. Opening and closing the menu ten times in a row leaves the game as it was: no slowdown, no leftover graphics on
      either screen.
  18. A Sparring Pokémon can be fought right after closing the menu, and the battle and the screens after it look as
      before.
  19. Saving on the island after using the menu, resetting and continuing works as before.

- **The two island tests that exist are edited,** since they assert the island as it was: the one that says the
  island's events are the Sparring Pokémon and nothing else now says the six and the Move Maestro, and the one that
  limits what the island's scripts may do keeps its limits for the Sparring Pokémon's scripts and leaves the Move
  Maestro's to the new test.
- **The three tests that play a new game** and Debug mode's own are not edited and must pass as they are.
- **The build's own checks, unchanged:** the stage check (the island is still a blank canvas whose events run only
  its own Gauntlet entries), the reachability check, the packers and the compile of every file with no warnings.

Before the ROM, the mock-ups are a check of their own, by the user: the look is approved from the images, and the
emulator checklist then asks whether the ROM matches them.

Prior art: the Sparring Pokémon's test and Debug mode's test in `tools/gauntlet`, and the emulator checklist of
`.scratch/debug-mode/`.

## Out of Scope

- Teaching a move: choosing a Pokémon, replacing one of its moves, and any change to a Pokémon.
- Move variants that exist in battle. No move's data or behaviour changes, and nothing records a choice.
- Heart Scales as a currency: a balance, spending, earning, and a price that means anything.
- The Move Maestro's tiers, and anything shown as locked.
- More moves than Flamethrower and Surf, status moves and their Move variants, and backgrounds for the other fifteen
  types.
- Balance. The seven examples' numbers and prices are placeholders.
- A Pokémon on the screen: its stats, its current moves, or whether it can learn the move.
- A full-screen application with a top screen of its own. The real Move Maestro may need one; this prototype does
  not.
- Frame-by-frame animation of the background, particles, and sprites that move on their own.
- The Move Maestro in a Stage, his place at the start of every Stage, and any dialogue beyond the two placeholder
  lines.
- Who the Move Maestro is in the story, and his own field sprite.
- The Ability Alchemist, the Nature Nanny and the item NPC.
- A way to take a screenshot or to run the ROM without the user.
- White 2.

## Further Notes

- **Four things are read from code and data, not seen,** and the work is ordered to meet them early: that a new
  member of a graphics archive packs and loads, which this branch has never done; that a bottom screen of the field
  has the video memory and the sprite room for two background layers, a panel layer, a text layer and the icons; that
  the menu can take input while a script waits; and that the bottom screen comes back clean after it. The user
  agreed that the Move Maestro and an empty screen with the Fire background come first and are looked at in the
  emulator before the menu is built on them.
- **How the script waits for the menu to close** is open, for the work to settle. The existing command returns as
  soon as the new screen is up. The expected way needs no new script command: at most one thin hook where the game
  changes the bottom screen for a script, so that the Move Maestro's screen is waited on until it says it is closed.
- **The DS has one blend setting per screen.** See-through panels over the background and a cross-fade between two
  backgrounds both need it, so the screen can have one of the two as drawn. If the mock-ups are approved with
  see-through panels, the change of type is the instant change the user agreed to as the fallback, or, if it costs
  little, a quick fade of the background's own colours through dark, which needs no blend.
- **The game's descriptions are three lines,** set for the move relearner's window. If they do not fit the width the
  mock-ups give them, the description's window is what gives way, not the game's text.
- **Surf's description ends "It can also be used for crossing water."** Surf becomes a key item in Gauntlet, so the
  line is wrong there; it stays in the prototype, since the Base move's text is the game's own.
- **A Priority variant of 60 power is stronger than any vanilla priority move,** and a Power variant of Flamethrower
  is close to Fire Blast. The examples were chosen to move several rows at once, and the user accepted them as
  placeholders.
- **`BRAINSTORM.md` says the variant is chosen when the move is learned** and that only the high power Heart Scale
  moves get variants. The two steps of this menu follow the first. What the menu shows for a move with no Move
  variants is not decided, and no example has none.
- **The price is per Move variant here.** Whether the real price belongs to the move, to the Move variant or to both
  is among the open questions of `BRAINSTORM.md`, and this prototype does not settle it.
- **The Move Maestro's two lines and the seven examples** were proposed in the session and accepted by the user as
  placeholders.
