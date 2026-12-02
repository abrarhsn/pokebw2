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

**Status:** resolved

- [x] New Game fades in and asks "Enter debug mode?" with Yes and No, the cursor on Yes, readable, with nobody on
      screen.
- [x] No, and B, lead to the gender selector, the name entry and the Recruitment scene exactly as before.
- [x] Yes leads, with no gender selector and no name entry, to a fade out and a fade in on the Debug island with
      control.
- [x] The debug player is a girl, named "Debug" on the trainer card, and the rival's name in the save is "Hugh".
- [x] The island's ground draws with its texture and the void around it is clean.
- [x] The camera follows the player to every edge, and the player cannot step off any of the four.
- [x] The time of day is the console's and the island's music plays; no zone is lit as the scenes' night.
- [x] The Debug mode flag is set in a Debug mode game and clear in a normal one.
- [x] Flying from the island reaches a city, and entering the player's house in Aspertia starts nothing.
- [x] Saving on the island, resetting and continuing returns to the same tile.
- [x] The game has 615 zones, the stage check and the reachability check pass, and the three tests that play a new
      game pass unedited.
- [x] The build has no compiler warnings.
- [x] The user has seen the island in the emulator and confirmed the ground, the camera and the edge.

## Comments

**2026-12-02, built (commits cfa21223da and 8d25726fa0).** How Yes reaches the save, settled by reading the code: the
new game's proc writes the flag into the save it is filling. The field's event work is not a copy: `GameData_Create`
points `gameData->eventWork` at the save's event work block (`getConstDataBlock`), and nothing between the new game's
proc and the first field clears that block (only `SaveControl_InitNewGame`, in `NewGame_Init`, does, before the
intro). So `NewGame_Exit` sets `EVENT_FLAG_GAUNTLET_DEBUG_MODE` (`GauntletDebugMode_Start`) right where it copies the
player into the save, after the intro has waited for the save data, and `EventFieldFirst_Create` reads it back. Nothing
travels with the game system's start, and the engine's debug entry point is not used.

What was built: the question in the intro's start, Yes setting a result of its own, the proc naming the player Debug
(a girl, the rival Hugh); `ZONE_BLACK_CITY_4` renamed `ZONE_DEBUG_ISLAND` and pointed at `MAP_MATRIX_M_BBUILL03` with
`AREA_0` (an unused outdoor area whose texture set is the plane's own), no camera bounds, `fly_from`, Route 1's music
(`SEQ_BGM_R_A`); the place name "Debug Island" took only data (a `PLACE_DEBUG_ISLAND` at the end of
`generated/places.txt` and its JSON), so it is in; the island in its own out-of-reach group; Gauntlet's C in
`src/gauntlet/gauntlet_debug_mode.c` choosing the spawn (tile 16, 20 facing up) and the setup script
(`NewGame_Global_DebugModeStart`, entry 3 of `global_new_game.s`, sharing `NewGame_Global_CommonStart` with the normal
start, then both scenes' end states). `BC_WF_ZONES` names the zone, but only an uncalled static function reads it, so
the zone stays the island.

Two things that surprised: Gauntlet's C file could not be added to ARM9 main, since any new zero-length entry in its
`delinks.txt` flips how dsd orders one of the existing zero-length Gauntlet entries against the file at the same address
("mixed section order"), wherever it goes; it is in overlay 12 beside `gauntlet_script.c`, which the game loads at boot
and keeps loaded, so the title's new game can call it. And the intro's fade-in now waits to end before the question;
the gender selector, on No, opens after it rather than during the fade.

Tests: `tools/gauntlet/test_debug_mode.py` (18) checks the island's header, flat walkable 32 by 32 ground, place name,
music, empty events and out-of-reach group, that the game has 615 zones and that no Fly place is the island; traces the
built Debug mode setup (both scenes ended, the money, shoes, menu entry and every flag the normal start sets, the
placeholder party only, no script setting the Debug mode flag); and compiles the C with clang to check the bedroom and
9600 without the flag, the island's tile and 9603 with it, and that starting Debug mode sets that flag alone. All 202
tests of `tools/gauntlet` pass, the three new-game tests unedited, and `compile_all.py` shows no warnings.

For the user to check in `./melon-run.sh` (New Game):
1. The game fades in and asks "Enter debug mode?" with YES and NO, the cursor on YES, readable, with nobody on screen
   over the gender selector's background (the menu window there has not been seen).
2. NO, and B, clear the question and lead to the gender selector, the name entry and the Recruitment scene as before.
3. YES fades the music and the screen out and fades in on the island with control: a girl, "Debug" on the trainer card.
4. The ground draws with its road texture, no missing or wrong-coloured tiles, and the void around it is clean.
5. The camera follows to every edge without jumping or stopping, and the player cannot step off any of the four edges.
6. The time of day is the console's, Route 1's music plays, and the banner names "Debug Island".
7. Fly from the island reaches a city; entering the player's house in Aspertia starts nothing, and nothing is lit as
   night by day.
8. Saving on the island, resetting and continuing returns to the same tile (and the Continue screen names the place).

Resolved on 2026-12-02: the user ran the ROM in the emulator and said "it works", then asked for the island to be a
quarter of its size. It was shrunk to the middle 16 by 16 tiles of its map (commit 4445714b1f), and the user confirmed
the smaller island in a second run: "looks good".

Review, 2026-12-02: the island's header has `"cycling": true`, which the spec did not ask for. It is left on, being harmless
and useful for crossing the island; the island's `easy_level` was set to 0 by ticket 03's review fix.
