# 07: The ferry between Virbank and Castelia runs

**What to build:** The player can sail from Virbank City to Castelia City and back, from the first minute of a new
game. This is the only link between the starting corner and the rest of Unova, and the first way of travelling that
Gauntlet writes, so it sets the pattern the other travel tickets copy.

An attendant stands at each pier, where vanilla's stood. Talking to one asks a single neutral yes or no question.
Yes plays the vanilla boarding animation where vanilla has one, changes the map, and a script of the arriving zone
fades the screen back in. No does nothing. There is no story flag, no price, no time of day, and no vanilla line.

Both scripts of each direction are entries of their zones' Gauntlet script files, with messages of their Gauntlet
text banks, and the departure reserves the arrival by its Gauntlet number. Vanilla's Virbank attendant is hidden by a
flag until the story clears it; Gauntlet's is always there. Vanilla's departure from Virbank also sets the map
replacement that draws the ship at Castelia's pier. Whether Gauntlet's does is decided here from what the pier looks
like without it, and raised with the user if it is not obvious.

`travel-inventory.md` has the vanilla scripts, the NPCs' places and the targets.

**Blocked by:** 04.

**Status:** ready-for-agent

- [ ] An attendant stands at Virbank's pier and at Castelia's on a new save.
- [ ] Each asks one yes or no question in Gauntlet's words, and No leaves the player where they are.
- [ ] Yes takes the player to the other pier, with the vanilla boarding animation where vanilla has one, and the
      screen fades back in on arrival with the player in control.
- [ ] No flag, variable, item or money is tested or changed, except what drawing the ship needs, if that is kept.
- [ ] The four scripts and their messages are Gauntlet's, and the stage check passes.
- [ ] What was decided about the ship at Castelia's pier is written in this ticket's comments.
- [ ] The scripts document shows the pattern for a trip: the question, the departure, the reserved arrival.
- [ ] The branch builds.

**For the user to confirm in the emulator:**

- [ ] The ferry runs from Virbank to Castelia and back.
- [ ] Refusing does nothing, and nobody else is at either pier.
