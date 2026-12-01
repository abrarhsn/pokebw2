# 09: The user's first emulator run: the player speaks, the talk moves back from the rail, music in the house

**What to build:** The changes the user asked for after playing the Recruitment scene for the first time, on
2026-12-01, agreed in a short grilling session and written into the spec the same day (its sections The walk, Where
the talk happens, The answer, The player's worry, The Musharna's cries, Music, and the dialogue, now 35 lines).

What the user saw, and what changes:

- **The house had no music.** The house's part silenced the music from its first frame. Now the house's own theme
  plays as the bedroom fades in and fades out at the first line through the wall; the quiet track starts when the
  camera shows the parents and runs on unbroken through the map change into the walk (the city's part no longer
  starts it again).
- **The Musharna's cries showed nothing.** Each of its two cries (in the house, and as it is carried off on a refusal)
  now shows "Musharna: Munnaa..." in the box the game uses for a Pokémon's cry, with the cry, as vanilla's Dreamyard
  shows the Latios and Latias (`ScreamMessage` with `PVPlay` and `PVWait`).
- **The walk hugged the streets' edges.** The route is re-plotted down the middle of each street, still ending at the
  outlook.
- **The player speaks outside.** Halfway, at the foot of the outlook's lower stair, the player stops and says lines
  12 and 13 to themselves, then climbs. With the men, the player asks questions (lines 15, 17, 20, 22, 25, 28), the
  first man has two new evasive lines (18 and 26), and on a refusal the player cries out (line 34) as the Machamp
  appear. The player's lines are speech balloons on the player with no name, as the men's are.
- **The men arrived where nobody could be seen.** At the rail, Aspertia's camera widens to the view, so the men stood
  at the screen's edge under the text boxes. Now the player pauses at the rail on that view; at the first man's call
  (line 14) the player turns with the exclamation emote and walks a few tiles back towards the men, with the Musharna,
  out of the wide view, and everything after happens there with the field's usual camera. Find where the widening
  stops (the city's camera areas, `res/field/cameras/areas/` and the field's camera-area code) and stage the talk
  clear of it.
- **The Musharna stood diagonally behind the player.** It now stands directly beside the player, on their right, for
  the whole talk. On a refusal the Machamp appear on the outside: one on the player's left, one on the Musharna's
  right. The second man still watches the Musharna (from where he can, now that it is beside the player).

The dialogue's words are the spec's, exactly. The rest of the scene (the house's staging, the outcome on each answer,
the end state, night, the designer's switch) does not change.

**Blocked by:** None (can start immediately).

**Status:** ready-for-human

- [x] The house's theme plays from the bedroom's fade-in and fades out at the first line through the wall.
- [x] The quiet track starts when the camera shows the parents and is not restarted by the city's part.
- [x] Both of the Musharna's cries show "Musharna: Munnaa..." in the cry's box, with the cry.
- [x] The walk goes down the middle of each street, with the Musharna following, and stops at the foot of the lower
      stair for lines 12 and 13 from the player.
- [x] The player pauses at the rail; line 14 comes from behind; the player turns with the exclamation emote and
      walks back, with the Musharna, to where the camera is the field's usual one; the rest of the talk happens there.
- [x] The Musharna stands directly beside the player, on their right, through the talk.
- [x] Lines 14 to 33 play in the spec's order and words, the player's from unnamed balloons on the player, the men's
      from unnamed balloons on the speaker.
- [x] On a refusal, the Machamp appear on the player's left and on the Musharna's right, and line 34 plays as they
      appear; the look left and right, the jump and the carrying off follow as before. (Amended on 2026-12-01 by the
      user: the Musharna backs away behind the player and the Machamp appear on the player's left and right.)
- [x] Both answers still end with the right outcome, nothing of the scene left behind, and the bedroom's arrival.
- [x] The built-data test covers what it can see of this: the new lines on each way through, both cries' messages, the
      house's music not silenced at the start, and the Musharna's tile beside the player.
- [x] The stage check, the reachability check and every `tools/gauntlet` test pass, on the default build and with the
      designer's switch; the branch builds with no compiler warnings.

**For the user to confirm in the emulator**, from a new game:

- [ ] Music in the house from the first frame, the change at the voices, and no gap into the walk.
- [ ] The cries' lines.
- [ ] The route down the middle of the streets.
- [ ] The thought at the foot of the stairs.
- [ ] Everyone visible during the talk, no text box over anyone, and the Musharna beside the player.
- [ ] The new dialogue reads well.
- [ ] On a refusal, the Machamp either side.

## Comments

### 2026-12-01, the implementer of ticket 09

Built on branch `rs-09`.

**Where the talk happens, and why.** Aspertia's camera areas are `res/field/cameras/areas/001.json`
(`ZONE_CAMERA_ASSIGNMENTS` in `system/zone/zone_data.c` gives the city file 1). It has one rectangle, tiles x 32 to 38
by z 709 to 715, over the outlook's top. Its camera blends from the wide view at z 709 to the field's usual one at
z 716, where the rectangle ends, and leaving it sets the usual camera exactly. The talk is on z 716, the top row of
the upper stairs, the first row clear of the rectangle:

- At the rail, the player stands at (37, 709) and the Musharna beside them at (38, 709), on the wide view.
- The men come up from the terrace and stop on the stairs at (37, 718) and (38, 718), out of the wide view's frame.
  The first man calls line 14 from there.
- The player shows the '!' emote, turns, and walks back 7 tiles with the Musharna, to (37, 716) and (38, 716). The
  Musharna stays directly beside the player, on the screen's right, for the whole talk.
- The second man watches the Musharna from below it. Before line 19 he steps up to (38, 717), right under it.
- On a refusal, after lines 32 and 33, the Musharna flinches back to (37, 715), behind the player and between them and
  the rail, still facing the men. Then the Machamp appear at (36, 716) and (38, 716), the player's left and right.
  This is the user's decision after the first build of this ticket, and the spec's "The answer" is amended to it: the
  talk's row is three tiles wide, so the first build's (39, 716) stood on the stairs' side wall. (37, 715) is in the
  rectangle of the wide view, but the camera follows the player's tile alone (`FieldCameraArea_Update(field->sceneArea,
  &field->playerPosition)`, `field/map/map.c`), and the player stays at (37, 716), so the view stays the usual one with
  the Musharna a tile above the player on screen.

**The music.** A map change plays the destination's music only when it isn't already playing
(`FieldSound_Control_Playing` drops a request for the track already on). `src/gauntlet/gauntlet_music.c` makes the
quiet track Aspertia City's own music while the scene's work says "to be played". A one-line `// Gauntlet:` hook at
the top of `GetZoneBGMOverrideID` (`system/sound/sound_field_sound.c`) asks it, and every choice of a zone's music goes
through that function. So the map change into the city finds the quiet track already playing and leaves it alone, and
the city's part no longer starts it. The hook is in ARM9 main, because a zone's music is chosen outside the field
overlays too, so the file is linked there: `config/b2_us/arm9/delinks.txt`, empty `.text` at 0x0202ff74. Once the
outcome is written, the city has its own music again.

**The rest:**

- **The house's music.** The house's own theme now plays from the first frame. `BGMFadeOut 30` fades it under the
  first line through the wall; it doesn't wait for the fade. The quiet track starts the moment the view has slid to
  the parents.
- **The two tracks** are single values now: `RECRUITMENT_SCENE_QUIET_BGM` and `RECRUITMENT_SCENE_TENSE_BGM` in
  `constants/gauntlet_recruitment_scene.h`. The scripts and the C use them.
- **The cries.** Each cry is `PVPlay`, then `ScreamMessage` "Musharna: Munnaa...", `PVWait`, `MessageWaitAdvance`,
  as Dreamyard does it. The house's and the city's text banks each have the line, since a cry box reads its own
  zone's bank.
- **The walk.** It goes from the door west 3 tiles along the square, then up the middle of the first street (x 43).
  It goes along the middle of the east-west street (z 753) and straight up the middle of the street north (x 53)
  through both crossings to the square at the outlook's foot. It ends at the foot of the lower stair, (46, 725),
  57 tiles. The Musharna follows one step behind, and every tile of both routes is walkable on the terrain.
- **The thought.** The player says lines 12 and 13 at the foot of the lower stair. Then both go up the one-tile
  stair and across the terrace, and climb the upper stairs side by side: the player up the middle (x 37), the
  Musharna at x 38.
- **The dialogue.** Lines 12 to 34 use the spec's words, checked against the spec. The player's lines are balloons on
  the player (actor 255).
- **Balloons at the top.** Every balloon from line 14 on is at the top of the screen (position 1). The automatic
  position would put the men's and the player's at the bottom, near the men two tiles below.
- **Small touches.** The player looks at the Musharna for line 20 and back at the men after it.
- **The refusal.** The order is the Musharna backing away, the balls, the Machamp, then line 34. Then the look left
  and right and the jump. Then the Musharna's cry box, and the carrying off once it is dismissed, with the Musharna a
  step behind the player.
- **The test.** `tools/gauntlet/test_recruitment_scene.py` now follows the actors' tiles through the movement lists,
  the music commands, the view's moves and the cry boxes. Nine new tests:
  - The city's lines match the spec's dialogue in order, speaker and words, on each way through.
  - Each of the Musharna's cries is followed by its line in a cry box, once on yes and twice on no.
  - Nothing silences the house before the first line, and the fade comes at that line.
  - The quiet track starts between the view's move and the parents' first line.
  - The city's part plays no music before the player's thought, and never the quiet track.
  - The Musharna stands beside the player at every line of the talk, up to line 34 on a refusal.
  - The player stands outside every camera rectangle of the city from line 15 on.
  - At line 34, the Musharna is behind the player and the Machamp stand on the player's left and right.
  - Every tile any actor steps onto in the city, and every actor's tile at each line, is walkable. The test reads the
    terrain through the zone's matrix: `TILE_FLAG_COLLISION` in each `terrain_0.csv` tile's flags.

  The first eight failed on the old scripts for the reasons expected: diagonal Musharna, talk in the wide view, no cry
  box, silenced house. The last two failed on the first build of this ticket: Musharna beside the player at line 34,
  and the Machamp on (39, 716).
- **Checked.** `python3 configure.py && ninja` builds, and the stage check and the reachability check pass.
  `compile_all.py` compiles 1796 of 1796 with no warnings. check_style and clang-format are clean on the changed C.
  All 136 `tools/gauntlet` tests pass on the default build. With `--skip-recruitment-scene` they pass too, including
  `PastTheScene`, and the default build was restored after.

**Calls of mine for the user to judge:**

- **The Musharna's flinch** is a quick step up and one to the left, facing the men throughout, through (38, 715).
- **"On their right" is the screen's right.** The Musharna is at x + 1 at the rail and in the talk, so it doesn't swap
  sides when the player turns. Facing the men, that is the player's own left.
- **Line 14's speaker is off screen.** The first man is nine tiles below the player, and the wide view doesn't show
  him. The balloon is at the top with its tail pointing down. That is meant as "a voice from behind", but look at it.
- **The Machamp's heights** are set to 9, the stairs' top as earlier tickets inferred it. The men's (5 on the terrace)
  carry on from ticket 05.

**For the user to look at in the emulator**, from a new game:

1. **The house's music.** It plays from the first frame, fades under "Dad: ...That's the third notice", and the quiet
   track starts as the view reaches the parents.
2. **No gap or restart into the walk.** The quiet track should play on through the door into the city.
3. **The house's cry.** "Musharna: Munnaa..." in the spiky cry box, with the cry.
4. **The route.** It should go down the middle of the streets, and nobody should walk through anything.
5. **The thought.** The player should stop at the foot of the lower stair, facing it, for the two lines in balloons
   on the player. Check that a balloon's tail points at the player, which vanilla never shows.
6. **The climb.** Side by side up the upper stairs, then the pause at the rail on the wide view.
7. **Line 14.** It comes from off screen. Then the '!', the turn and the walk back as the camera returns to normal.
8. **The talk.** Everyone visible, each balloon at the top and over no one, and the Musharna beside the player
   throughout.
9. **The refusal.** The Musharna flinches back behind the player, and the Machamp appear either side of the player.
   Then "H-hey! Let go!", the look and jump, the Musharna's cry box, and the carrying off with the Musharna behind.
10. **Yes.** The men lead off down the stairs, and the player and the Musharna follow.
