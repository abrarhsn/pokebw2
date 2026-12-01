# 05: The city: the walk to the outlook and the offer

**What to build:** The city's part of the Recruitment scene, in place of the skeleton's placeholder line. The player
arrives outside their own front door with the Musharna beside them, in an empty Aspertia, to a quiet piece of music.
They walk a fixed route north through the city and up to the outlook, the Musharna following, and stop at the rail.
After a pause two men in suits come up the same way and stand between the player and the only way down. The music
turns tense. The player and the Musharna turn to face them. One man talks and the other watches the Musharna; their
lines come from speech balloons with no names. They know the player's name, say the Musharna can do something no
other can, repeat the parents' words about the notices, the end of the month and the house, offer to make the debt
disappear, and ask whether the player will come with them.

The player answers yes or no, and the game records which: "went willingly" or "taken by force". On yes, the two
closing lines play, the men turn and lead the way, the player and the Musharna follow, and the screen and the music
fade to black. On no, for now, the screen and the music fade at once; ticket 06 stages the refusal. Either way the
bedroom's arrival follows as the skeleton has it.

The Musharna is its own actor in the city, the men are both the male clerk, and none of the three is left in the city
once the scene is over, including on a ROM built with the designer's switch. The lines are those of the spec, 12 to
21, in the city's text bank for the user to edit. The two tracks are provisional picks, each a single value, offered
to the user with the spec's other candidates.

The spec has the decisions (`.scratch/recruitment-scene/spec.md`): the walk, the answer, who is in it, sound, and the
dialogue. Its notes have the route (80 tiles, the lower stair one tile wide, the upper stairs three) and say that the
walk may be shortened with a cut if it drags, which the user judges.

**Blocked by:** 01, 02.

**Status:** ready-for-agent

- [ ] The player and the Musharna arrive outside the front door and walk to the outlook's rail without stopping on
      anything, with the Musharna keeping to the player.
- [ ] The men come up after a pause, the music changes as they appear, and the player and the Musharna face them.
- [ ] Lines 12 to 19 play from balloons pointing at the right man, with no name shown.
- [ ] The yes or no window appears after the question.
- [ ] Yes: lines 20 and 21, the men lead, the player and the Musharna follow, the screen and the music fade, and the
      scene's state is "went willingly".
- [ ] No: the screen and the music fade, and the scene's state is "taken by force".
- [ ] After the scene the city has no men and no Musharna, on a played save and on a ROM built with the designer's
      switch.
- [ ] Each of the two tracks is one value to change.
- [ ] The built-data test also checks that yes ends as "went willingly" and no as "taken by force", both with the
      scene marked as played, and that the city's events show none of the scene's actors once it is over.
- [ ] The stage check and the reachability check pass, and the branch builds with no compiler warnings.

**For the user to confirm in the emulator**, from a new game:

- [ ] The walk's length: shown in full, or to be cut.
- [ ] The men read as a threat before they speak.
- [ ] The two tracks, or others from the candidates.
- [ ] Yes ends as described, and the bedroom follows.
- [ ] The city is empty when walked through afterwards.
