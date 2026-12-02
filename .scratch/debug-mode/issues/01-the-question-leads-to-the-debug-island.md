# 01: The question leads to the Debug island

**What to build:** Debug mode's whole shape, end to end, with nothing on the island yet. A new game fades in and asks
"Enter debug mode?" with Yes and No, the cursor on Yes, before the gender selector. No, or B, goes on to the gender
selector, the name entry and the Recruitment scene exactly as today. Yes shows no gender selector and no name entry:
the save is created as in a normal new game, the music and the screen fade out, and the player fades in from black on
the Debug island with control, as a girl named "Debug", with neither scene to come.

The Debug island is one of the unused placeholder zones, repurposed and renamed after the island, so the game keeps
its 615 zones. Its ground is one of the ROM's unused flat planes, 32 by 32 tiles, every tile walkable, drawn with an
outdoor area's textures in a void, with no camera bounds. It has no events at all in this ticket. Its header lets the
player fly from it and gives it a calm route's music, and its place name is "Debug Island" if the place-name list
takes a new entry through data alone; if not, the vanilla name stays and a comment here says so. It stays a blank
canvas, belongs to no Stage, and stays on the out-of-reach list in a group of its own whose reason says what it is
and that only a Debug mode game reaches it.

A Debug mode game sets one saved flag of Gauntlet's own, once, which is what later debug features test. Where a new
game starts is chosen by a Gauntlet function: the island for a Debug mode game, the bedroom otherwise. A Debug mode
game gets a setup of its own, which shares the normal one's starting money, Running Shoes, Pokémon menu entry and 24
Fly destinations and leaves both scenes in their end state, as the designer's switch does. Until ticket 02 it also
gives the placeholder party, so that the menu and Fly work; the normal new game's setup script is not changed. The
rival's name is "Hugh" as in any new game.

The spec has the decisions (`.scratch/debug-mode/spec.md`). Its notes leave one thing to settle here: how the Yes
answer reaches the save, by the new game's proc writing the flag into the save it is filling or by the choice
travelling with the start of the game system. The engine's unused debug entry point is not the way. The notes also
say what to do if the chosen unused zone turns out to be read by any code.

The scripts' and the stages' documents are brought up to date with the island, the flag and the question.

This ticket ends with the user's look in the emulator. Tickets 02 and 03 wait for it, since three things about the
ground are read from code and not yet seen: the textures, the camera and the edge.

**Blocked by:** None (can start immediately).

**Status:** ready-for-agent

- [ ] New Game fades in and asks "Enter debug mode?" with Yes and No, the cursor on Yes, readable, with nobody on
      screen.
- [ ] No, and B, lead to the gender selector, the name entry and the Recruitment scene exactly as before.
- [ ] Yes leads, with no gender selector and no name entry, to a fade out and a fade in on the Debug island with
      control.
- [ ] The debug player is a girl, named "Debug" on the trainer card, and the rival's name in the save is "Hugh".
- [ ] The island's ground draws with its texture and the void around it is clean.
- [ ] The camera follows the player to every edge, and the player cannot step off any of the four.
- [ ] The time of day is the console's and the island's music plays; no zone is lit as the scenes' night.
- [ ] The Debug mode flag is set in a Debug mode game and clear in a normal one.
- [ ] Flying from the island reaches a city, and entering the player's house in Aspertia starts nothing.
- [ ] Saving on the island, resetting and continuing returns to the same tile.
- [ ] The game has 615 zones, the stage check and the reachability check pass, and the three tests that play a new
      game pass unedited.
- [ ] The build has no compiler warnings.
- [ ] The user has seen the island in the emulator and confirmed the ground, the camera and the edge.
