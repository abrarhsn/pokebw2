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

**Status:** ready-for-agent

- [ ] The Move Maestro stands two tiles to the left of the start with Alder's sprite, facing the start, and the six
      Sparring Pokémon are where they were and fight as before.
- [ ] Talking to him turns him to the player and shows his first line.
- [ ] The bottom screen fades to the Fire background, as approved, drifting upward with no seam, flicker or
      wrong-coloured tile.
- [ ] The top screen shows the island with no message box while the screen is open.
- [ ] The player cannot walk or open the field menu while the screen is open.
- [ ] B closes it with the cancel sound; the bottom screen fades back to what it showed before, and he says his
      second line.
- [ ] Opening and closing it ten times in a row leaves no slowdown and no leftover graphics on either screen.
- [ ] A Sparring Pokémon can be fought right after, and saving on the island, resetting and continuing works.
- [ ] The new test passes: a seventh NPC with Alder's sprite; his script shows a message, changes the bottom screen
      to the Move Maestro's, returns it and shows a second message, in that order; it starts no battle, gives no
      item and no Pokémon, sets no flag and no saved work, and changes no map.
- [ ] The two edited island tests pass, and the tests that play a new game and Debug mode's own pass unedited.
- [ ] Every vanilla bottom screen keeps its number, and the save screen opens from the menu as before.
- [ ] The build passes its stage check and its reachability check with no compiler warnings, and the changed C
      passes the style check and clang-format.
- [ ] The documents describe the Move Maestro, the new bottom screen and how a new graphic is added.
- [ ] The user has looked at it in the emulator.
