# 03: The explanation, the slip and the dive

**What to build:** The rest of the scene, lines 18 to 64, the same on both branches except Fennel's line about
consent.

The explanation (18 to 40): the quiet track starts, Alder walks back toward the window as he explains Team Plasma
and his memory, Burgh says what he has seen and why nobody has been told, and Fennel introduces herself and walks
over to the Musharna, which backs off with its cry and then holds still for her. She says what the Musharna can do,
how the memories work, that the player goes in as themselves and that the Musharna stays behind. The player does not
believe it.

The slip and the debt (41 to 52): the music cuts dead as Alder turns from the window and asks who the youngster is.
Burgh goes to his side; Fennel goes back to the console and faces it. The player's next line is the first that is
not hostile. They ask how the men knew of the debt, Alder admits to having the family looked into, Burgh reacts, and
Alder promises to pay it all himself.

The agreement and the dive (53 to 64): Fennel refuses to start the machine on someone who has not agreed, in the
words that fit how the player came, and asks the player herself. The player steps forward, the first movement they
make by themselves, and agrees. The last track plays. The player walks to the bedside and stops, the Musharna goes to
the head of the bed by the machine's tank, Fennel to the console, and Alder and Burgh stand back. Alder asks the
player to bring back what they find as it was, and Burgh faces him for a held moment. After Fennel's last line the
Musharna cries, the room shakes once, and the screen and the music fade slowly to white, into the ending ticket 01
built. Nobody is shown lying down.

There is no yes or no window anywhere. Each piece of music is a single value.

The spec has the decisions (`.scratch/briefing-scene/spec.md`): the blocking's steps 4 to 7, the four parts of the
music, the dive's effects, the dialogue. Its notes list what to watch here: how the bed and the machine look on
screen and whether the bedside reads as the place to stand, and the strength of the shake.

**Blocked by:** 02.

**Status:** ready-for-agent

- [ ] Lines 18 to 64 play in order on both branches, 54 only when taken by force and 55 only when gone willingly,
      and the text bank's words match the spec's.
- [ ] The quiet track starts at line 18, the music stops at line 41, and the last track starts with the agreement.
- [ ] Alder walks toward the window during the explanation and turns from it at line 41.
- [ ] Fennel walks to the Musharna, which backs away with its cry at line 28 and then stays for her.
- [ ] At the slip Burgh goes to Alder's side and Fennel returns to the console.
- [ ] The player steps forward before line 57, and the scene shows no yes or no window and no menu.
- [ ] The player stops at the bedside, the Musharna by the tank and Fennel at the console, and nobody stands on the
      bed.
- [ ] The Musharna cries, the room shakes once, and the screen and the music fade to white.
- [ ] Every tile an actor steps on is walkable on the lab's terrain, and nobody ends on another actor's tile.
- [ ] Both branches end in the state ticket 01 gave: the bedroom, the Briefing scene played, the Recruitment
      scene's outcome unchanged.
- [ ] The test checks each of the above on both branches and passes, with the stage check and the reachability
      check.
- [ ] The branch builds with no compiler warnings.

## Comments
