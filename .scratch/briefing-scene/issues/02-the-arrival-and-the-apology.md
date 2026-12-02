# 02: The arrival and the apology

**What to build:** The scene's opening, lines 0 to 17, in place of the skeleton's placeholder line. The lab fades in
with Alder at the east window with his back to the room, Fennel at the machine's console and Burgh by the desk,
already in place. The two men walk the player and the Musharna in from the stairs in single file, one ahead and one
behind. The first man announces the player; Alder dismisses the men without turning, and they leave by the stairs
with the stairs' sound and are not seen again. Alder turns and walks up to the player, who steps back as the Musharna
moves in front of them.

Then the apology, which is the only part of the scene that reads the Recruitment scene's outcome. Taken by force: the
second man's remark, the player's frightened and angry lines, Burgh crossing the room to stand between Alder and the
player, Fennel turning round from the console for the first time, and Alder owning the order. Went willingly: the
player's wary line and Alder's thanks and apology for the secrecy and the hurry, with nobody crossing the room. Both
join at the player asking who these people are, Burgh's two lines saying who, and the player doubting that a champion
could need them. After line 17 the scene goes on to the skeleton's white fade, until ticket 03.

Every line is a speech balloon on its speaker with no name shown. Alder, Burgh, Fennel, the men and the Musharna are
created by the script before the fade-in, so the lab's events hold none of them and none is left afterwards. Fennel
is the female scientist's sprite, a single value. The room stays silent throughout.

The spec has the decisions (`.scratch/briefing-scene/spec.md`): the blocking's steps 1 to 3, who is in the scene,
speech, the dialogue, and the room's layout in its notes. Its notes list what to watch here: that those who follow
the player in can appear at the stairs without popping, that balloons sit well in so small a room, and that Alder's
sprite has three frames nobody has identified.

**Blocked by:** 01.

**Status:** ready-for-agent

- [ ] The lab fades in with Alder, Fennel and Burgh in place, and nobody pops into view.
- [ ] The men walk the player and the Musharna in, line 1 plays with the entered name, Alder dismisses them, and
      they leave by the stairs.
- [ ] Alder turns and walks up; the player steps back and the Musharna moves in front of them.
- [ ] Taken by force: lines 2, 4 and 7 to 11 play and none of 5, 12 and 13; Burgh ends between Alder and the player,
      and Fennel has turned round.
- [ ] Went willingly: lines 5, 12 and 13 play and none of 2, 4 and 7 to 11; Burgh and Fennel stay where they are.
- [ ] Lines 6 and 14 to 17 play on both branches, and the text bank's words match the spec's.
- [ ] No line calls the player a boy or a girl, and the player's own model is the one chosen.
- [ ] Every tile an actor steps on is walkable on the lab's terrain, and nobody ends on another actor's tile.
- [ ] The lab's events hold none of the scene's actors, and the lab entered after the scene is empty.
- [ ] The test checks each of the above on both branches and passes, with the stage check and the reachability
      check.
- [ ] The branch builds with no compiler warnings.

## Comments
