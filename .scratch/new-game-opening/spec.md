# New game opening: gender, name, Aspertia

Status: resolved

Built on 2026-11-30 and confirmed by the user in the emulator the same day.

Agreed with the user on 2026-11-30, in a grilling session. Terms are those of `GLOSSARY.md`, where **New game
opening** was added in the same session. It changes one decision of the blank-canvas spec (`.scratch/blank-canvas/`),
which kept the whole vanilla opening.

## Problem Statement

A new game of Gauntlet still plays the vanilla opening before the player gets control in Aspertia. Juniper fades in,
greets the player, talks about Pokémon, shows a Cinccino, asks the player's gender and confirms it, asks the name and
confirms it, asks the rival's name and confirms it, and then gives a farewell speech about the journey. A full-screen
season banner and a long camera fly-over of Unova follow. None of it belongs to Gauntlet, whose story has nothing to
do with Juniper or the rival, and all of it stands between pressing New Game and playing. The designer, who starts a
new game every time a change is tried in the emulator, sits through it every time.

## Solution

The new game opening keeps only what makes the save the player's own: choosing a gender and entering a name. After
New Game, the screen fades from black straight into the gender selector, which shows the two player models and
nothing else: no text, no Juniper. Choosing one goes to the name entry screen. Confirming the name ends the opening:
the music and the screen fade out, and the existing fade from black brings the player into Aspertia, outdoors at the
city's fly position, with control. There are no confirmations, no rival naming, no season banner and no fly-over.

This is a stand-in. The story's own opening (the research firm, the debt, the Musharna machine) is later work, and it
will be Gauntlet's own rather than anything of Juniper's.

## User Stories

The player:

1. As a player, I want New Game to take me straight to choosing my gender, so that I start making my save at once.
2. As a player, I want the gender selector to show only the two player models, so that the choice is clear without
   anyone talking.
3. As a player, I want no professor on screen at any point, so that the opening does not suggest a story Gauntlet
   does not tell.
4. As a player, I want my gender choice to take effect as soon as I pick it, so that I am not asked twice.
5. As a player, I want to enter my name right after choosing my gender, so that the two choices sit together.
6. As a player, I want the name I confirm on the name entry screen to be final, so that I am not asked again whether
   it is right.
7. As a player, I want no rival to name, so that I am not asked about a character Gauntlet does not have.
8. As a player, I want the intro's music to play under the gender and name screens, so that the opening is not silent.
9. As a player, I want the music and the screen to fade out once my name is entered, so that the opening ends
   cleanly.
10. As a player, I want no season banner when the new game starts, so that nothing stands between my name and the
    stage.
11. As a player, I want no fly-over, so that I am playing as soon as the opening ends.
12. As a player, I want to fade in from black in Aspertia, outdoors at the city's fly position, so that I arrive where
    Stage 1 begins.
13. As a player, I want control the moment the fade ends, so that I can move at once.
14. As a player, I want the season to still follow the clock, so that the seasonal maps look as they should.
15. As a player, I want my gender to show in everything that depends on it (my model in the field, the starting bag),
    so that the shortened opening loses nothing.
16. As a player, I want my save to be created as in vanilla, so that saving later in the game works.
17. As a player, I want "Creating save data…" to appear only if the save is not ready yet, so that I am not shown a
    message for nothing.
18. As a player, I want the placeholder party, the Running Shoes and the Pokémon menu entry to be there as they are
    now, so that nothing of Stage 1 is lost.
19. As a player, I want Continue to work after saving, so that a game started this way is a normal save.
20. As a player, I want no flash of a wrong frame between the name entry and the fade into Aspertia, so that the hand
    off looks deliberate.

The designer:

21. As the stage designer, I want a new game to reach Aspertia within a few button presses, so that trying a change
    in the emulator is quick.
22. As the stage designer, I want the opening's text, Juniper's lines and the rival's default name left in the game's
    data, so that they stay as reference and nothing that names them breaks.
23. As the stage designer, I want the changes to be small edits in the game's own files, so that merging `main` in
    touches little and the removal is easy to see.
24. As the stage designer, I want the story's opening to be free to come later, after the spawn, so that this stand-in
    does not shape it.
25. As the stage designer, I want the rival's name in the save to be "Hugh", so that vanilla text past Stage 1 that
    names the rival never shows a blank.
26. As the stage designer, I want the branch to build with no warnings and the stage check to pass, as every change
    on the branch must.

## Implementation Decisions

How the opening runs today, found while grilling:

- The new game's proc alternates two pieces: the intro, which plays a table-driven script of commands, and the name
  entry proc. It runs the intro, the player's name entry, the intro again ("Your name is X?"), the rival's name entry
  (pre-filled with "Hugh" from the game's own text) and the intro a last time, until the intro reports that it is
  done. It then copies the player, the settings and the rival's name into the save and starts the game system with
  the opening entry point.
- The intro's first script also starts creating the save in the background, and its farewell script waits for that
  to finish. The intro writes the player's gender from the gender selector.
- The opening entry point clears VRAM, sets the season from the clock, shows the season banner, plays the fly-over
  (one of the game's 3D demos, skippable with any button) and then starts the first-field event. The debug entry
  point already goes straight to the first-field event, so the game supports skipping both.
- The first-field event loads Aspertia at its fly position, runs the new-game setup script (flags, money, the
  placeholder party) and fades in from black. Neither the intro nor the fly-over sets any event flag or variable.

The changes:

- **Edits in place, no Gauntlet file.** The change only removes vanilla behaviour, so it is made in the game's own
  files, as ticket 02 of the blank canvas did in the first-field event, and not in a separate Gauntlet file with a
  hook.
- **The intro's scripts.** The intro starts in a short script that still starts the save creation, fades in from
  black and starts the intro's music, then goes straight to the gender selector. Juniper's greeting, the Pokémon part
  and "tell me about yourself" are no longer reached.
- **The gender selector.** It is shown with the two player models and no text box. The "Are you a boy? Or a girl?"
  line and the "right?" yes/no are removed, so the choice is final.
- **Asking the name.** The intro sets the result that asks for the name entry, pauses the save, fades out and ends,
  without Juniper's "I'd like to know your name" line.
- **After the name.** The intro's player-named run goes straight to the end: it reports that it is done, waits for
  the save to be created (with vanilla's "Creating save data…" when it is not ready), fades the music and the screen
  out and ends. "Your name is X?", the rival's scripts and the farewell speech are no longer reached, and Juniper's
  sprite is never faded in.
- **The rival.** The new game's proc never runs the rival's name entry. It writes "Hugh", the same default from the
  game's text, as the rival's name, so the save holds what a vanilla player who accepted the default would have.
- **The opening entry point.** It still clears VRAM and sets the season from the clock, but it neither shows the
  season banner nor plays the fly-over, and goes straight on to the first-field event. The banner is skipped only
  here; it still shows wherever else vanilla shows it.
- **Unchanged:** the first-field event, the spawn point, the new-game setup script, the placeholder starting state,
  and the text banks. Juniper's lines and the rival's default stay in the text data, now unused by the opening.
- Commands of the intro, entries of its script tables and steps of the opening that are no longer reached may be left
  or removed, whichever keeps the edit smaller and the build free of warnings.

## Testing Decisions

A good test here checks what the player sees, not which script entries run: that New Game reaches the gender selector
with nothing before it, not that a table points somewhere else.

- **The built ROM, by hand,** which is the only place the behaviour can be seen, through `./melon-run.sh` at a new
  game. The checklist:
  1. New Game fades from black into the gender selector, with no text and no Juniper at any point.
  2. Picking a gender goes straight to the name entry, with no confirmation.
  3. Confirming the name goes straight to the fade out, with no confirmation, no rival naming and no speech.
  4. No season banner and no fly-over; the fade from black brings the player into Aspertia at the city's fly
     position, with control.
  5. The intro's music plays under the gender and name screens and fades out at the end.
  6. No wrong frame flashes between the fade out and the fade into Aspertia.
  7. Both genders: the field model matches the choice.
  8. The placeholder party, the Running Shoes and the Pokémon menu entry are there.
  9. Saving, resetting and continuing returns to the same place, with the same name and gender.
- **The rival's name** is "Hugh" in the save. It can be seen only where vanilla text names the rival, none of which
  is reachable in Stage 1, so it is checked by reading the save's rival name in the emulator's memory or by reading
  the code, not by playing.
- **The build** compiles every file with no warnings and runs the stage check, which this change does not touch.

Prior art: the blank canvas's hand checklist in the emulator (`.scratch/blank-canvas/spec.md`, testing decisions,
and ticket 02's items for the user to confirm).

## Out of Scope

- The story's own opening: the research firm, the debt, the Musharna machine, or any scene after the spawn.
- The title screen, its menu and Continue.
- The name entry screen itself: its layout, its default names, its length limit.
- Choosing a different spawn point or a different first stage.
- The season banner anywhere other than the start of a new game, and the 3D demos other than the opening's.
- Removing Juniper's or the rival's text from the text data.
- White 2.

## Further Notes

- This changes the blank-canvas spec's decision that the title, Juniper's speech, the name entries, the season banner
  and the fly-over stay vanilla. The title stays vanilla; the name entries are cut down to the player's own.
- A wrong gender pick can be undone only by resetting, since the confirmation is gone. The user accepted this.
- The intro ends at full black, while the fly-over ended through its own wipe and brightness reset. The first-field
  fade from black is expected to cope, as it already does for the debug entry point, but this is the hand-off to
  watch in the emulator.
- The Cinccino cry the new game's proc preloads for the intro is no longer played. Leaving the preload in or taking it
  out makes no difference to the player.
