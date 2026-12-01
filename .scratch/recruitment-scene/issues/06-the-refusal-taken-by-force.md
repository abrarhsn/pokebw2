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

**Status:** ready-for-human

- [ ] On no, lines 22 and 23 play, then two Poké Balls open with their sound and each Machamp cries as it appears.
- [ ] The Machamp stand on the tiles left and right of the player.
- [ ] The player faces left, faces right, and jumps in place with the exclamation emote and its sound.
- [ ] The Machamp, the player and the Musharna leave together, and the screen and the music fade while they move.
- [x] The scene's state is "taken by force", and the bedroom's arrival follows.
- [x] Yes plays exactly as before.
- [x] After the scene the city has no Machamp, on a played save and on a ROM built with the designer's switch.
- [x] The built-data test passes unchanged in what it claims: both answers end with the scene marked as played and
      the right outcome recorded.
- [x] The stage check passes, and the branch builds with no compiler warnings.

**For the user to confirm in the emulator**, from a new game, answering no:

- [ ] The Machamp arrive with the ball's sound and their cries.
- [ ] The player's fright is plain: left, right, the jump.
- [ ] The carrying off reads as against their will.
- [ ] The bedroom follows, as on yes.

## Comments

### 2026-12-01, the implementer of ticket 06

Built on branch `rs-06`, in `GauntletAspertiaCity_RecruitmentScene_Refuse` of `res/field/scripts/gauntlet_aspertia_city.s`
and the city's text bank (lines 22 and 23, `GauntletAspertiaCity_Text_ThatsAShame` from 225 and
`GauntletAspertiaCity_Text_NotReallyAsking` from 226):

- **The Poké Ball's sound is `SEPlay SEQ_SE_BOWA2`.** The script command calls `GFL_SoundSEPlay`, the very call the
  field's own Poké Ball effect makes with this sound (`SpecialPokemonEvent_Appear`, and Dragonspiral Tower's gimmick),
  so it plays in the field. Its sequence is on `PLAYER_SE_PSG` (player 4), which the script's sound tracking covers
  (`SE_PLAYER_COUNT` 5), and its bank is loaded on demand like most field sounds, not from the global group. The
  script command with the ball's visual effect, `SpecialPokemonAppear` (0x20f), was not used: it needs the
  special-Pokémon gimmick's models, which only the legendaries' zones load, and Aspertia has none.
- **The Machamp** are actors the script creates, 227 at (35, 709) facing right and 228 at (37, 709) facing left
  (`OBJ_CODE_POKEMON_MACHAMP`, `ActorNew` alone, as 90 of vanilla's 93 `ActorNew` do: an actor's height is taken from
  the terrain unless disabled, so no height is guessed). Each appears on its ball's sound, then cries (`PVPlay
  SPECIES_MACHAMP, 0`, `PVWait`). The map change at the end leaves neither, on a played save and on the designer's
  switch alike; no hide flag was taken.
- **The fright**: the player faces left, waits 16 frames, faces right, waits 16, shows the '!' (with its own sound)
  and jumps in place facing right (`MOVEMENT_STAY_JUMP_RIGHT_8F`); the '!' is a wait of its own, so the jump follows it.
- **The carrying off**: the Musharna cries (`PVPlay SPECIES_MUSHARNA`, no wait), then all move down together at
  walking speed: the men 8 tiles as on yes, the Machamp and the player 6, the Musharna 6. The player faces the rail
  with the direction locked and the walking animation held (`SET_FACE_DIRECTION_LOCK_FLAG`, `SET_ANIM_PAUSE_FLAG`,
  vanilla's idiom for being pushed in Castelia's gym), so they slide backwards without stepping; the Musharna is
  dragged backwards the same way. Both flags are cleared at the end of the movement, before the map change. The
  screen and music fade 24 frames in, as on yes, then `RecruitmentSceneEndState RECRUITMENT_SCENE_TAKEN_BY_FORCE`.
- **The test**: `test_recruitment_scene.py` now records what the player sees and hears on each way through (who
  speaks, sound effects, cries, the answer) and gains `test_the_men_answer_a_refusal_before_anything_else_happens`
  (225 then 226 speak after a no, before any sound), `test_a_refusal_brings_out_two_machamp_each_from_a_poke_ball`
  (ball, Machamp's cry, ball, Machamp's cry) and `test_going_willingly_brings_out_no_machamp`. The first two failed
  on ticket 05's plain fade and pass now; the existing checks of both outcomes are unchanged and pass.
- **Not done**: `docs/scripts.md` still lists the city's actors as 224 to 226; the Machamp's ids, 227 and 228, are
  said in the script's comment. Ticket 04 renamed `OBJ_CODE_127` to `OBJ_CODE_MUSHARNA`, which came in with the merge.
- **Checked** after merging `gauntlet`'s tip (with tickets 04 and 07): `ninja` builds with the stage check and the
  reachability check passing; `compile_all.py --version b2_us` compiles 1795 of 1795 with no warnings; all 125 tests
  of `tools/gauntlet` pass (4 skipped, those of the designer's switch). On a build with
  `configure.py --skip-recruitment-scene` all 125 pass too (3 skipped); reconfigured without it afterwards.

For the user to look at in the emulator, from a new game, answering no:

- Each ball's sound as its Machamp appears, and whether a Machamp popping in with no ball animation reads well enough
  (the field has no ball effect a script can use here; a white flash with `FadeEx` would be the next thing to try).
- The two Machamp's cries, then the Musharna's as they move off.
- That the Machamp stand at the player's left and right on the platform's height, and the Musharna behind on the
  right, not overlapping the right Machamp.
- The look left, look right, the '!' and the jump: whether the jump right after the '!' reads as fright, or should
  come with it or face the men instead.
- That the player slides backwards without stepping and still faces the rail, that it reads as carried and against
  their will, and that the men walk ahead down the stairs without anyone passing through anyone before the fade.
- That the bedroom follows with the player walking normally (the held animation and the direction lock cleared).
