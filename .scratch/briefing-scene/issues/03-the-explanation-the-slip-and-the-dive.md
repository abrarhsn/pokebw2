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

**Status:** ready-for-human

- [x] Lines 18 to 64 play in order on both branches, 54 only when taken by force and 55 only when gone willingly,
      and the text bank's words match the spec's.
- [x] The quiet track starts at line 18, the music stops at line 41, and the last track starts with the agreement.
- [x] Alder walks toward the window during the explanation and turns from it at line 41.
- [x] Fennel walks to the Musharna, which backs away with its cry at line 28 and then stays for her.
- [x] At the slip Burgh goes to Alder's side and Fennel returns to the console.
- [x] The player steps forward before line 57, and the scene shows no yes or no window and no menu.
- [x] The player stops at the bedside, the Musharna by the tank and Fennel at the console, and nobody stands on the
      bed.
- [ ] The Musharna cries, the room shakes once, and the screen and the music fade to white.
- [x] Every tile an actor steps on is walkable on the lab's terrain, and nobody ends on another actor's tile.
- [x] Both branches end in the state ticket 01 gave: the bedroom, the Briefing scene played, the Recruitment
      scene's outcome unchanged.
- [x] The test checks each of the above on both branches and passes, with the stage check and the reachability
      check.
- [x] The branch builds with no compiler warnings.

## Comments

### 2026-12-02: built (5e42e7eadb)

**What was built.** Lines 18 to 64 in the lab's text bank with the spec's words, one entry a line (a long line scrolls
inside its one balloon), and the script from line 17 to ticket 01's ending, which it now leads into: the old
`FadeOutWhite` is replaced by the shake and the slow white. The outcome is read a second time for line 54 (taken by
force) or 55 (anything else), and once more, with the same test, for Burgh's walk to Alder's side, which starts from
wherever ticket 02 left him. No yes or no window and no menu.

**Positions chosen.** Explanation: Alder walks slowly from (13, 6) back to the window, (14, 7), and turns his back to
the room before line 18. After line 27 Fennel walks from the console (8, 6) down and along to (11, 7), below the
Musharna; it turns to her and backs off to (11, 5) with its face held, and line 28 is its cry (`PVPlay` and a balloon
on it, as in the house); after line 29 she steps up to (11, 6) beside it, where it stays until the dive. Slip: Alder
faces left at (14, 7) before line 41; Burgh goes to (13, 7), at Alder's side, facing him (from (12, 6) by (12, 7) on
taken by force, one step up from the desk otherwise); after line 45 Fennel walks back below the player to (8, 6) and
faces the console; Burgh turns to the player for line 46 and back to Alder (?) for line 50. Agreement: Fennel faces
right for lines 53 to 56 (Alder and the player are both east of her, so one turn serves both); the player steps right,
slowly, from (10, 6) to (11, 6) before line 57, their first move since line 17. Dive (after line 60): the player round
by row 7 to the bed's east side, (7, 7), below the console, facing the bed; the Musharna along row 5 to (8, 5), next
to the machine at (7, 5) and above Fennel. That is a judgement call: the tile nearest the bed's head is (4, 6), on the
far side, but Fennel's line says "up here by the tank" from the console, and (8, 5) is beside the machine, a tile from
her, and reached in a straight line. Fennel faces the console; Alder and Burgh stay at (14, 7) and (13, 7), Burgh
watching the player. After line 61 Burgh turns to Alder for 45 frames and back. Emotes: Alder ... before 21 and 45,
the player ? before 22 and 42, Burgh ? before 50.

**Music commands.** `BGMPlay BRIEFING_SCENE_EXPLANATION_BGM` (`SEQ_BGM_E_N_SWAN`) before line 18 (BGMPlay fades the
silence out over 6 frames); `BGMPlayEx BRIEFING_SCENE_SLIP_BGM, BRIEFING_SCENE_SLIP_FADE_FRAMES`
(`SEQ_BGM_SILENCE_FIELD` over 0 frames, a volume move of no frames, so a dead stop) before line 41;
`BGMPlay BRIEFING_SCENE_DIVE_BGM` (`SEQ_BGM_D_01`) before line 53; at the end `BGMFadeOut
BRIEFING_SCENE_DIVE_BGM_FADE_FRAMES` (150) with the white fade.

**Shake and white.** `EvCameraShake 0, BRIEFING_SCENE_SHAKE_STRENGTH, 3, BRIEFING_SCENE_SHAKE_STEPS, 1, 0, 1, 5`:
strength 1, vertical only, 6 swings, the decay of vanilla's smallest shake (the Abyssal Ruins' wall). Then
`FadeEx BRIEFING_SCENE_DIVE_FADE_SCREENS, 0, 16, BRIEFING_SCENE_DIVE_FADE_SLOWNESS` (both screens to white, 10 frames
between steps where the field's own white fade waits 4), the music fade, `FadeExWait`, then ticket 01's end state and
map change as before.

**What the tests check.** The walk now follows `BGMPlayEx` (a fade then a piece), `EvCameraShake` and `FadeEx`'s fades
to white. On both branches: every balloon of the lab is lines 1 to 64 in order with the spec's words on the right
speakers, 54 only on taken by force and 55 only otherwise; no answer or menu in the lab; the explanation's piece
between 17 and 18, a fade of 0 into silence between 40 and 41, the Dreamyard between 52 and 53, and no other music
change but the end's fade; Alder nearer the window by line 24, his back to the room at 40, turned to the player at 41
on the same tile; Fennel at the console for 27, the Musharna a tile further from her at 28 with its cry just before,
Fennel beside it at 30, the Musharna unmoved from 29 to 52; Burgh beside Alder at 43, Fennel at the console facing it
from 47 to 52; the player unmoved from 17 to 56 and a tile further into the room at 57; from 61 to 64 the player beside
the bed, the Musharna beside the machine, Fennel beside the console facing it, Alder and Burgh further back; the bed,
machine and console not walkable and nobody stepping on the bed; after line 64 one shake of strength
`BRIEFING_SCENE_SHAKE_STRENGTH`, then the white fade, then the music fade, with the cry before 64. The Recruitment
scene's cry test now counts only the cries before the lab. 184 tests in tools/gauntlet pass (5 skipped; 4 on the
switch's build, which was built and tested too, then reconfigured back); `compile_all.py` 1797 of 1797 with no
warnings; the build, with the stage and reachability checks, passes.

**To watch in the emulator.** Left unticked: that the shake reads as the machine starting and not an earthquake
(strength 1 may be too faint), and that the `FadeEx` white is slow enough and lands cleanly into the bedroom's fade
from white with the music gone, since the map change used to follow the field's own `FadeOutWhite`. Also: whether
(7, 7) reads as the bedside and (8, 5) as by the tank; balloons in the crowded corner by the console at lines 60 to 64;
the long balloons' line widths with a 7-letter name (lines 54, 55, 23); whether the cut at 41 is dead or clicks;
whether N's theme suits the explanation and whether the Dreamyard should start at 53 or with the dive.

2026-12-02, review fixes (f24b760be7): Alder's walk back to the window now starts as line 18 shows and is waited on
after it, rather than finishing before he speaks; the test walk tracks which actors are still moving at each line,
checks that Alder is at line 18, and stops on any actor moved again before `ActorCommandWait`. For the emulator:
whether line 18's balloon follows Alder as he walks or its tail is left behind. The texts `DidntKnowWhat` and
`LookedIntoBurgh` are now `KnewWhatTheydBeAsked` and `LookedIntoQuestion`. `EvCameraShake`'s arguments are named
(`BRIEFING_SCENE_SHAKE_PERIOD`, `_DECAY_X`, `_DECAY_START`, `_DECAY_INTERVAL`). Reading the engine showed that the
decay raises the sideways amplitude from 0 to 1, so the shake is mostly vertical, not vertical only. `FadeEx`'s screens
are now `BRIEFING_SCENE_FADE_MAIN_BLACK`, `_SUB_BLACK` and `_BOTH_WHITE`, which replaces
`BRIEFING_SCENE_DIVE_FADE_SCREENS`. The comments no longer count the outcome's reads, docs/scripts.md names all three and says the Recruitment scene is
two map changes, and the lines this scene pushed past the wrap are rewrapped.
