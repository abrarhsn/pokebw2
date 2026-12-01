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
- [x] After the scene the city has no men and no Musharna, on a played save and on a ROM built with the designer's
      switch.
- [x] Each of the two tracks is one value to change.
- [x] The built-data test also checks that yes ends as "went willingly" and no as "taken by force", both with the
      scene marked as played, and that the city's events show none of the scene's actors once it is over.
- [x] The stage check and the reachability check pass, and the branch builds with no compiler warnings.

**For the user to confirm in the emulator**, from a new game:

- [ ] The walk's length: shown in full, or to be cut.
- [ ] The men read as a threat before they speak.
- [ ] The two tracks, or others from the candidates.
- [ ] Yes ends as described, and the bedroom follows.
- [ ] The city is empty when walked through afterwards.

## Comments

### 2026-12-01, the implementer of ticket 05

Built on branch `rs-05`, in `res/field/scripts/gauntlet_aspertia_city.s` and its text bank:

- **The actors are created by the script** (`ActorNew`, then `ActorSetGPosition` for their height), not zone events:
  the Musharna is 224 (`OBJ_CODE_127`, beside the player at (48, 762) before the fade-in), the man who talks 225 and
  the one who watches the Musharna 226 (both `OBJ_CODE_CLERK_M_67`). Ids from 224 up are those vanilla's scripts give
  the actors they create. The city's events are unchanged and hold no NPC, so the map change at the end leaves nobody,
  on a played save and on the designer's switch alike, and **no hide flag was taken** (0x0076 to 0x007e are untouched).
  If ticket 04 renames `OBJ_CODE_127`, its use here follows the rename at the merge.
- **The walk**: the player goes west 3, north 11, east 7, north 12, east 1, north 14, west 16 (up the lower stair and
  across the terrace) and north 16 (up the upper stairs) to the rail at (36, 709), 80 tiles at the normal walking speed
  (`WALK_*_8F`), facing up. The Musharna takes the same route one step behind, and its last step goes to (37, 710),
  behind the player on the right, so that the tiles left and right of the player, (35, 709) and (37, 709), stay free
  for ticket 06's Machamp. Checked on the terrain's collision: no tile of either route is blocked, and the two never
  share or swap a tile.
- **The men**: after a pause of 90 frames they are created on the terrace at (36, 723) and (37, 723), height 5, out of
  view, the tense track starts, and they walk 11 tiles north up the upper stairs to (36, 712) and (37, 712), on the only
  way down. Line 12 is said to the player's back; the player shows the '!' emote, then the player and the Musharna face
  down, each toward one man. Lines 13 and 15 to 19 come from 225's balloon, 14 from 226's, after `WordSetPlayerName`.
- **The answer**: line 19 is followed by the ferry's `YesNoWindow 0x8010`. Yes: lines 20 (225) and 21 (226); the men
  face down and walk 8 tiles down, the player and the Musharna follow 6 tiles two steps behind, the screen and the
  music fade (`FadeOutBlackQ`, `BGMFadeOut 30`), and the work is set to went willingly. No jumps to
  `GauntletAspertiaCity_RecruitmentScene_Refuse`, a plain fade that sets taken by force: **the place for ticket 06**,
  which stages the Poké Balls, the Machamp and the carrying off there, before the fade. Both join
  `GauntletAspertiaCity_RecruitmentScene_End`, which reserves the bedroom's arrival and changes the map as the skeleton
  did. Lines 22 and 23 are not in the bank yet; they are ticket 06's.
- **The tracks**: one `BGMPlay` line each, commented: `SEQ_BGM_E_EMOTION` for the walk (alternatives
  `SEQ_BGM_E_N_SWAN`, `SEQ_BGM_SW_D_N_ROOM`, `SEQ_BGM_D_06`) and `SEQ_BGM_DARK_TRINITY` for the men (alternatives
  `SEQ_BGM_E_ACHROMA`, `SEQ_BGM_E_7_SAGE`, `SEQ_BGM_E_PLASMA`).
- **The test**: `test_recruitment_scene.py` gains `test_the_player_answers_the_men_yes_or_no` (both answers are ways
  through, one question each, as ticket 02 asked) and `test_yes_goes_willingly_and_no_is_taken_by_force`. Both failed on
  the skeleton and pass now. `docs/scripts.md` names the actors' ids and the question.
- **Ticket 03 merged in**: both answers end with its end state, `RecruitmentSceneEndState RECRUITMENT_SCENE_WENT_WILLINGLY`
  and `..._TAKEN_BY_FORCE`, in place of a `WorkSetConst`; the city adds no `FlagSet` to the macro, having no hide flag.
- **Checked** after that merge: `ninja` builds with the stage check (615 blank canvases) and the reachability check
  (476 reached, 139 listed) passing; `compile_all.py --version b2_us` compiles 1794 of 1794 with no warnings; all 119
  tests of `tools/gauntlet` pass (the 4 skipped are those of the designer's switch). On a build with
  `configure.py --skip-recruitment-scene`, `test_recruitment_scene` passes too (16 run, 2 skipped).

For the user to look at in the emulator, from a new game:

- The walk's length: 80 tiles at walking speed, about 20 seconds; whether to keep it or cut it (a fade from the city's
  middle to the foot of the stairs would be the natural cut).
- That the city's music does not play audibly before the quiet track: the zone's own theme starts on the map change and
  `BGMPlay` replaces it while the screen is still black.
- That the Musharna's sprite walks (and floats) sensibly behind the player, on the stairs too, and keeps to the player.
- That the men are out of view when they appear on the terrace, that they climb the stairs at the right height (5 on
  the terrace is inferred from the notes; the engine corrects an actor's height from the terrain as it moves), and
  that they read as a threat before they speak.
- That each balloon points at the right man (225 is on the player's side, x 36; 226 on the Musharna's, x 37) and that
  the lines fit their boxes, line 13 with a long name especially.
- Yes: the walk off and the fade, then the bedroom.
- After either answer, walking back to the outlook finds the city empty.
