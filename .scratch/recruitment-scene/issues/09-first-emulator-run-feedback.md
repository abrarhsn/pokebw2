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

**Status:** ready-for-agent

- [ ] The house's theme plays from the bedroom's fade-in and fades out at the first line through the wall.
- [ ] The quiet track starts when the camera shows the parents and is not restarted by the city's part.
- [ ] Both of the Musharna's cries show "Musharna: Munnaa..." in the cry's box, with the cry.
- [ ] The walk goes down the middle of each street, with the Musharna following, and stops at the foot of the lower
      stair for lines 12 and 13 from the player.
- [ ] The player pauses at the rail; line 14 comes from behind; the player turns with the exclamation emote and
      walks back, with the Musharna, to where the camera is the field's usual one; the rest of the talk happens there.
- [ ] The Musharna stands directly beside the player, on their right, through the talk.
- [ ] Lines 14 to 33 play in the spec's order and words, the player's from unnamed balloons on the player, the men's
      from unnamed balloons on the speaker.
- [ ] On a refusal, the Machamp appear on the player's left and on the Musharna's right, and line 34 plays as they
      appear; the look left and right, the jump and the carrying off follow as before.
- [ ] Both answers still end with the right outcome, nothing of the scene left behind, and the bedroom's arrival.
- [ ] The built-data test covers what it can see of this: the new lines on each way through, both cries' messages, the
      house's music not silenced at the start, and the Musharna's tile beside the player.
- [ ] The stage check, the reachability check and every `tools/gauntlet` test pass, on the default build and with the
      designer's switch; the branch builds with no compiler warnings.

**For the user to confirm in the emulator**, from a new game:

- [ ] Music in the house from the first frame, the change at the voices, and no gap into the walk.
- [ ] The cries' lines.
- [ ] The route down the middle of the streets.
- [ ] The thought at the foot of the stairs.
- [ ] Everyone visible during the talk, no text box over anyone, and the Musharna beside the player.
- [ ] The new dialogue reads well.
- [ ] On a refusal, the Machamp either side.
