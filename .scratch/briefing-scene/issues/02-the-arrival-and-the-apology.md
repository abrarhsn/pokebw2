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

**Status:** ready-for-human

- [ ] The lab fades in with Alder, Fennel and Burgh in place, and nobody pops into view.
- [ ] The men walk the player and the Musharna in, line 1 plays with the entered name, Alder dismisses them, and
      they leave by the stairs.
- [ ] Alder turns and walks up; the player steps back and the Musharna moves in front of them.
- [x] Taken by force: lines 2, 4 and 7 to 11 play and none of 5, 12 and 13; Burgh ends between Alder and the player,
      and Fennel has turned round.
- [x] Went willingly: lines 5, 12 and 13 play and none of 2, 4 and 7 to 11; Burgh and Fennel stay where they are.
- [x] Lines 6 and 14 to 17 play on both branches, and the text bank's words match the spec's.
- [x] No line calls the player a boy or a girl, and the player's own model is the one chosen.
- [x] Every tile an actor steps on is walkable on the lab's terrain, and nobody ends on another actor's tile.
- [x] The lab's events hold none of the scene's actors, and the lab entered after the scene is empty.
- [x] The test checks each of the above on both branches and passes, with the stage check and the reachability
      check.
- [x] The branch builds with no compiler warnings.

## Comments

### 2026-12-02: built (43f158ce2c)

**What was built.** Lines 0 to 17 in the lab's text bank with the spec's words, one entry a line (a long line scrolls
inside its one balloon), and the script in place of the placeholder; after line 17 it goes on to the white fade. The
cast is created on the black screen: Musharna 224, the first man 225 (announces), the second 226 (remarks), Alder 227,
Burgh 228, Fennel 229 (`BRIEFING_SCENE_FENNEL_OBJ_CODE`, the female scientist's sprite, in the scene's header). The
outcome is read once (`WorkCmpConst` on taken by force; anything else plays the willing lines); the shared dismissal
and Alder's line 6 are subroutines both branches call. Every line is a balloon on its speaker at the position 0 (the
engine's choice); the only box is line 0. No music command in the lab.

**Blocking chosen.** Alder (14, 7) facing the east wall; Burgh (13, 8) facing the desk at (12, 8); Fennel (8, 6) facing
the console at (7, 6). The men, the player (moved there with `ActorSetGPosition` after the map change) and the Musharna
wait hidden on the stairs' tile (10, 2) and come up one after another 8 frames apart, each shown on the stairs as the
one ahead steps off, then down the corridor at x 11: first man (11, 7), player (11, 6), Musharna (11, 5), second man
(11, 4). This is a judgement call against "create them on a corridor tile": appearing on the stair tile and walking
off it is how vanilla's arrival by stairs looks, where appearing on (11, 2) would be a pop. The men leave the other
way: the second straight up, the first round the player by x 10, each stepping back onto the stairs and hidden there
with `SEQ_SE_KAIDAN` (the only sound effect besides the emotes). Alder turns and walks to (13, 6); the player (!)
backs off to (10, 6) facing him; the Musharna drifts down to (11, 6) in front. Taken by force: after line 7 Burgh (!)
and Fennel turns to face the room; after line 8 Burgh walks (13, 7), (12, 7), (12, 6) and faces Alder, between him and
the Musharna and player. Went willingly: nobody walks. The player shows ? before line 17. No stairs sound on arrival,
as the spec lists only the men leaving.

**What the tests check.** The shared new-game walk now follows hidden flags and records created actors; a line's
positions and a map change's leave out hidden actors. On both branches: lines 1 to 17 open the lab's balloons in
order with the spec's words on the right speakers, F lines only on taken by force and W lines only otherwise, and a
work of 0 or 255 hears the willing lines; no box but line 0; no gendered word in the bank; the cast's object codes,
and no actor created for the player; only Alder, Burgh and Fennel in view at the fade-in; the player, the Musharna and
the men come into view only on the stairs; single file at line 1; each man last seen stepping onto the stairs after the
stairs' sound, two of them, both gone by line 6; Alder facing the wall at lines 1 and 3; Alder nearer, the player
further, the Musharna beside the player on Alder's side by the player's first line; Burgh between and Fennel turned
(in place) at lines 9 to 17 on taken by force, both unmoved on went willingly; every tile stepped and stood on
walkable, the stairs' tile only stepped onto by the men leaving; no two actors in view on one tile; no music command
before line 17. 175 tests in tools/gauntlet pass (5 skipped, the switch's); `compile_all.py` 1797 of 1797 with no
warnings; the build, with the stage and reachability checks, passes. The switch's build was not rebuilt for this
ticket (only scripts and a header constant changed).

**To watch in the emulator.** That the file comes up the stairs without popping and the stair tile does not draw anyone
oddly; that the camera, centred on the hidden player at the stairs, shows Alder, Burgh (row 8) and Fennel at the
fade-in; where the engine puts each balloon in so small a room, and that none hides a speaker; whether (14, 7) is at a
window and (13, 8) reads as by the desk; that the player's step back and the Musharna's drift read as fear and loyalty;
Alder's sprite's three unknown frames. The first three criteria are left for that pass.
