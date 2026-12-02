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

**Status:** ready-for-human

- [x] On either answer, the Recruitment scene's fade leads to the lab's upper floor, not to the bedroom.
- [ ] The lab fades in empty, silent and lit as at night with the console's clock at midday, the placeholder line
      shows, and the screen fades to white.
- [x] The player fades in from white with control in the bedroom, on the real clock, with the placeholder starting
      state unchanged.
- [x] The Briefing scene's state is "not in play" after a new game's setup, "to be played" from the Recruitment
      scene's black screen, and "played" after the scene; the Recruitment scene's outcome is unchanged by it.
- [x] Nothing starts the scene again: entering the lab later, leaving the house and coming back, or saving,
      resetting and continuing.
- [x] A save whose Briefing state is "not in play" never starts the scene.
- [x] The lab entered after the scene plays the town's own music and follows the clock.
- [x] A ROM built with the designer's switch starts a new game in the state the two scenes leave.
- [x] The extended test passes on every way through both scenes, and so do the night's test, the new game's test,
      the stage check and the reachability check.
- [x] Whether a box shows over black is settled, and line 0 is in or dropped accordingly.
- [x] The documents describe the new ending of the Recruitment scene, the Briefing scene and its saved work, and
      say that the designer's switch records went willingly.
- [x] The branch builds with no compiler warnings, with the designer's switch and without it.

## Comments

### 2026-12-02: built (cbc1172c32)

**What was built.** `EVENT_WORK_GAUNTLET_BRIEFING_SCENE` is 0x4054, renamed in `generated/vars.txt` after the same
search as Gauntlet's other works (no script, events file, data or C by name, hex or decimal; outside every indexed
range). Its values (not in play 0, to be played 1, played 2), the player's arrival tile (11, 2) facing down beside the
stairs, and the lab's music while the scene is to be played (`SEQ_BGM_SILENCE_FIELD`) are in
`include/constants/gauntlet_briefing_scene.h`; `BriefingSceneEndState` (`include/asm/gauntlet_briefing_scene.inc`)
sets the work played. The city's `GauntletAspertiaCity_RecruitmentScene_End` now sets the Briefing scene to be played,
reserves `GauntletStriatonCity4_Event_BriefingScene` and changes the map to the lab; the lab's script shows line 0 over
black, fades the room in, shows a placeholder box, fades to white, writes the end state and changes the map to the
bedroom; the bedroom's arrival, renamed `GauntletAspertiaCity2_Event_ArriveAfterBriefingScene`, fades in from white.
The new game's switch writes both end states. `gauntlet_night.c` forces the night while either scene is to be played,
and `gauntlet_music.c` gives the lab silence while the Briefing scene is to be played. No new hook in the game's code.
`docs/scripts.md` gains the Briefing scene and its work, and its "taken by force" for the switch is now "went
willingly"; `docs/stages.md` follows.

**Line 0 is in.** The Recruitment scene's fade (`FadeOutBlackQ`) is the master brightness of both screens, which hides
every layer, a box included. The field's other black (`CallFieldFadeOut`) is a brightness blend of every layer but BG1,
where a box is drawn, and vanilla's Route 21 shows a box over it. So the lab's script, on the master-black screen, first
starts that blend on both screens (`CallFieldFadeOut 1, 0`, which does not touch the master brightness), then lifts the
main screen's master brightness (`FadeEx 1, 16, 0, 0`), shows the box, and fades the room in with `FadeEx 2` for the
sub screen and `CallFieldFadeIn 1, 0` for the blend. Vanilla never runs this exact sequence; the spec's note now says
how it was settled.

**What the tests check.** The new `tools/gauntlet/test_briefing_scene.py` plays a new game with the Recruitment
scene's walk (which now records the works at each map change and the fades): both answers go from the city to the lab;
the lab loads with the scene to be played and the outcome written; the lab's arrival is the reserved script and no map
script; the player arrives on a walkable tile beside the stairs; line 0 is a box with the spec's words before the
fade-in; the lab ends on a white fade and the bedroom fades in from white; every way ends in the bedroom with the scene
played and the outcome kept (yes willingly, no by force), nothing reserved; nothing starts from the end state in the
house, the city, the lab or Striaton, nor from any state of the work without the city's reservation; no actor left in
the lab; every lab tile walked is walkable. It compiles `gauntlet_music.c` with clang and checks that the lab is silent
only while the scene is to be played, and plays the town's theme (the same as its header's) otherwise. On the switch's
build it checks the new game has the Briefing scene played and the player gone willingly, and the Recruitment test's
`PastTheScene` check (saved state equals what the scenes leave) now covers both scenes. `test_recruitment_night.py`
checks the lab's lights at 23:00 too, and compiles `gauntlet_night.c` to check the night holds while either scene is to
be played and only then. 160 tests, all passing on the default build (5 skipped: the switch's) and on the switch's build
(4 skipped); `compile_all.py` 1797 of 1797 with no warnings; both builds with no warnings, the stage and reachability
checks passing in them.

**Left for the emulator.** Whether "Hours later..." actually reads over black (the sequence above is reasoned from the
code, not seen), and that the room fades in cleanly after it with no flash on either screen; that the lab looks as at
night with the clock at midday, and is silent. Those are the two unticked criteria. The bedroom's criterion is ticked
on the tests' evidence (the fade in from white, the scene played so the clock rules again, the new game's starting state
unchanged), but the emulator pass should still watch the white fade, the bedroom's fade-in and that control comes back.

**Unexpected.** None of vanilla's scripts fades only one screen with `FadeEx` (modes 1 and 2); the sub screen's
bottom layer BG1 is not covered by the blend, so if the sub screen draws anything on BG1 it shows for the moment
between `FadeEx 2` and the end of the blend's fade-in.


### 2026-12-02: the user's first emulator runs

The first two runs stayed black after the Recruitment scene's fade, at line 0: the box over the brightness blend
waited for a key that could not be seen. Line 0 is dropped (`53201531f9`), the lab fades in with `FadeInBlack`, and
the spec says so. On the third run the user confirmed that the lab fades in and the scene plays. The night, the
silence and the rest of the checklist are still to be confirmed in ticket 04.
