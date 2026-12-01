# 06: The refusal: taken by force

**What to build:** What happens when the player says no, in place of ticket 05's plain fade. The first man says it is
a shame, the second that they were not really asking. Each man sends a Machamp out of a Poké Ball, with the ball's
sound and the Machamp's cry, and the two appear on the tiles at the player's left and right. The player looks left,
looks right and jumps in place with an exclamation mark. Then the Machamp, the player and the Musharna move off
together, the Musharna crying, and the screen and the music fade to black. The scene's state is "taken by force", as
ticket 05 already records, and the bedroom's arrival follows as on yes.

The player is carried, not walked: the movement goes where it is drawn, since a scripted movement checks no
collision. No Machamp is left in the city afterwards, including on a ROM built with the designer's switch. The lines
are the spec's 22 and 23. The only sounds added are the ball's and the cries.

The spec has the decisions (`.scratch/recruitment-scene/spec.md`): the answer, who is in it, and sound. Its notes
list one thing to watch here: the Poké Ball's opening sound is played by the game from C only, and must be shown to
play from a script.

**Blocked by:** 05.

**Status:** ready-for-agent

- [ ] On no, lines 22 and 23 play, then two Poké Balls open with their sound and each Machamp cries as it appears.
- [ ] The Machamp stand on the tiles left and right of the player.
- [ ] The player faces left, faces right, and jumps in place with the exclamation emote and its sound.
- [ ] The Machamp, the player and the Musharna leave together, and the screen and the music fade while they move.
- [ ] The scene's state is "taken by force", and the bedroom's arrival follows.
- [ ] Yes plays exactly as before.
- [ ] After the scene the city has no Machamp, on a played save and on a ROM built with the designer's switch.
- [ ] The built-data test passes unchanged in what it claims: both answers end with the scene marked as played and
      the right outcome recorded.
- [ ] The stage check passes, and the branch builds with no compiler warnings.

**For the user to confirm in the emulator**, from a new game, answering no:

- [ ] The Machamp arrive with the ball's sound and their cries.
- [ ] The player's fright is plain: left, right, the jump.
- [ ] The carrying off reads as against their will.
- [ ] The bedroom follows, as on yes.
