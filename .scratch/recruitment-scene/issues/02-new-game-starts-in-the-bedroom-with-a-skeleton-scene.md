# 02: A new game starts in the bedroom and plays a skeleton of the scene

**What to build:** The Recruitment scene's whole shape, end to end, with nothing in it yet. After the New game
opening the screen fades in on the bedroom of the player's house, not outdoors, and the player has no control. A
scene of three parts runs by itself, each part showing one placeholder line so that it can be seen: the house's part,
which ends by changing the map to the tile outside the front door; the city's part, which ends by fading to black and
changing the map back; and the bedroom's arrival, which fades in and gives control. From then on the game is as it is
today: the placeholder party, the Running Shoes, the field moves, every Fly destination, the whole world open. The
scene never starts again on that save.

One saved work of Gauntlet's holds the scene's state, with four values: not in play, to be played, went willingly,
taken by force. The new game's setup sets it to "to be played", the house starts the scene on that value and on no
other, and the city's part writes the outcome before the last map change. The skeleton always writes "went
willingly"; ticket 05 adds the answer.

The automated test on the built data starts here, beside the new game's own test and in its manner: it reads the
built scripts and events, needs a build and skips without one. The tools that assume the old start (the reachability
check's starting zone, the new game's test) follow the new one, and the documents that say where a new game starts
are brought up to date.

The spec has the decisions (`.scratch/recruitment-scene/spec.md`): where the scene sits, what starts it, and the three
scripts over two map changes. Its notes list one thing to watch here: that the house's script starts on the first
field of a new game before the player can move.

**Blocked by:** None (can start immediately).

**Status:** ready-for-agent

- [ ] A new game fades in on the bedroom of the player's house with the player unable to move.
- [ ] The three parts play in order, each with its placeholder line, across both map changes, and end with control in
      the bedroom.
- [ ] The scene's state is "to be played" after the new game's setup and "went willingly" after the scene.
- [ ] Leaving the house and coming back, and saving, resetting and continuing, do not start the scene again.
- [ ] A save whose state is "not in play" never starts the scene.
- [ ] The placeholder starting state is unchanged, and the new game's existing test passes.
- [ ] The new test passes: the new game leaves the scene to be played, the house starts it on that state only, and
      every way through the scene's scripts ends with it marked as played.
- [ ] The stage check and the reachability check pass, and the branch builds with no compiler warnings.
- [ ] The documents say that a new game starts in the bedroom and name Gauntlet's new saved work.

**For the user to confirm in the emulator**, from a new game:

- [ ] After the name entry the bedroom fades in, and the buttons move nothing until the scene is over.
- [ ] The three placeholder lines appear, in the house, outside the front door and not again.
- [ ] Control comes back in the bedroom, the party and the town map are as before, and walking out and back in starts
      nothing.
- [ ] Saving, resetting and continuing returns to the same place with the scene still over.
