# 01: The fade leads to the lab and on to the bedroom

**What to build:** The Briefing scene's whole shape, end to end, with nothing in it yet. After the Recruitment
scene's fade to black, on either answer, the screen fades in on the upper floor of Fennel's old lab in Striaton City
with the player standing by the stairs and unable to move. The room is empty, silent and lit as at night whatever the
console's clock says. One placeholder line shows, so that the scene can be seen; then the screen fades to white, and
the player fades back in from white with control in their bedroom, on the real clock. From then on the game is as it
is today: the placeholder party, the Running Shoes, the field moves, every Fly destination, the whole world open. The
scene never starts again on that save, and the lab entered later is an ordinary empty room playing the town's music.

One saved work of Gauntlet's holds the Briefing scene's state, with three values: not in play, to be played, played.
A new game leaves it at "not in play". The Recruitment scene's ending, once its screen is black, writes its outcome
as before, sets the Briefing scene to be played, and changes the map to the lab with the Briefing scene reserved as
the arrival, where it used to go to the bedroom. The Briefing scene's ending, once its screen is white, sets its work
to "played" and changes the map to the bedroom. The Recruitment scene's outcome is never overwritten. While the
Briefing scene is to be played, the forced night holds and the lab's music is silence.

The designer's switch keeps its name and now starts a new game past both scenes: the Recruitment scene's work at
went willingly, the Briefing scene's at played.

The automated test that plays a new game on the built data is extended to follow it through both scenes, and its
checks that assume the Recruitment scene ends in the bedroom follow the new ending. The night's test is extended to
the Briefing scene's state. The scripts and stages documents are brought up to date, including the sentence that
wrongly says the designer's switch ends "with taken by force".

The spec has the decisions (`.scratch/briefing-scene/spec.md`): how the two scenes join, the night, the silence, the
designer's switch. Its notes list one thing to settle here: whether a box is readable over a black screen. If it is,
"Hours later..." (line 0) goes in with this ticket; if not, the line is dropped and the spec says so.

**Blocked by:** None (can start immediately).

**Status:** ready-for-agent

- [ ] On either answer, the Recruitment scene's fade leads to the lab's upper floor, not to the bedroom.
- [ ] The lab fades in empty, silent and lit as at night with the console's clock at midday, the placeholder line
      shows, and the screen fades to white.
- [ ] The player fades in from white with control in the bedroom, on the real clock, with the placeholder starting
      state unchanged.
- [ ] The Briefing scene's state is "not in play" after a new game's setup, "to be played" from the Recruitment
      scene's black screen, and "played" after the scene; the Recruitment scene's outcome is unchanged by it.
- [ ] Nothing starts the scene again: entering the lab later, leaving the house and coming back, or saving,
      resetting and continuing.
- [ ] A save whose Briefing state is "not in play" never starts the scene.
- [ ] The lab entered after the scene plays the town's own music and follows the clock.
- [ ] A ROM built with the designer's switch starts a new game in the state the two scenes leave.
- [ ] The extended test passes on every way through both scenes, and so do the night's test, the new game's test,
      the stage check and the reachability check.
- [ ] Whether a box shows over black is settled, and line 0 is in or dropped accordingly.
- [ ] The documents describe the new ending of the Recruitment scene, the Briefing scene and its saved work, and
      say that the designer's switch records went willingly.
- [ ] The branch builds with no compiler warnings, with the designer's switch and without it.

## Comments
