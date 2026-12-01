# 08: The Recruitment scene passes as a whole

**What to build:** The scene is finished and the user has seen it finished. The user plays the spec's emulator
checklist in one sitting, from a new game, once for each answer, and settles what was left to their eye and ear:
Dad's sprite, the walk's music, the men's music, whether the walk is cut, and the wording of every line. Each choice
is put in, the documents say how things now stand, and each open note of the spec is settled or carried forward.

This ticket needs the user at the emulator, so an agent prepares it and cannot close it alone.

**Blocked by:** 03, 04, 05, 06, 07, 09, 10.

**Status:** ready-for-human

- [ ] The spec's checklist of twelve items (`.scratch/recruitment-scene/spec.md`, Testing Decisions) passes in the
      emulator, played by the user.
- [ ] Dad's sprite is the user's choice.
- [ ] The walk's and the men's music are the user's choices.
- [ ] The walk is shown in full or cut, as the user decided.
- [ ] The dialogue is as the user edited it, in the text banks, and still names no creditor, no cause for the debt,
      neither man and not the firm.
- [ ] Each of the spec's "not checked" notes has its answer written beside it, and anything the user chose to leave
      is carried forward by name.
- [ ] The built-data test passes, and so do the new game's test, the stage check and the reachability check.
- [ ] `docs/stages.md` and `docs/scripts.md` say where a new game starts, what the scene is, and what flags and
      works Gauntlet now has.
- [ ] The branch builds with no compiler warnings, with the designer's switch and without it.
- [ ] The spec's status and every ticket's say that the work is resolved.

## Comments

### 2026-12-01, the code review's fixes

The code review of the scene ran on `gauntlet` at d968cb8b77, on its standards and on the spec. What came of it:

**Fixed:**

1. The house's message comments quote its text bank exactly: `{0100:0}` where they had `{player}`, and the `{be00}`
   of `CantCoverIt`.
2. The bedroom's arrival no longer shows the skeleton's placeholder line; it fades in and gives control, as a new game
   of the designer's switch does, and the line is gone from the text bank. The test checks that nothing is said once
   the scene ends and that it ends on the tile and facing where a new game starts.
3. The front door is heard and seen. The house's part now changes the map onto the city's tile of the door, (47, 761);
   the city's part, with the screen black, hides the player and the Musharna there, fades in, opens the door with its
   own animation and sound (`BMHndAudioVisualAnimPlay`, as vanilla's arrival through a door goes), lets the player out
   and a step aside and the Musharna after them, and closes the door. The house keeps its `SEQ_SE_KAIDAN`: vanilla's
   own way out of a house plays it as the screen fades (`EntranceEffect_DepartureCallback`, going from an indoor zone
   to an outdoor one with no door prop on the inside), and the comment says so. The test checks that the city's part
   starts on the front door and that the door opens and then closes before anyone speaks.
5. The second man watches the Musharna: for line 14 he steps round from (37, 712) to the Musharna's right, (38, 710),
   turned left to it, and stays so while the first man talks; on either answer he walks off down column 38.
6. The bedroom's tile and facing are defined once, `RECRUITMENT_SCENE_BEDROOM_X`, `_Z` and `_DIRECTION` in
   `include/constants/gauntlet_recruitment_scene.h`, which the spawn (`LoadAspertiaCitySpawnInfo`) and the scene's last
   `MapChangeCore` both use.
7. The test reads the scene's four states, and the bedroom, from that header.
8. Identical movements are shared, as vanilla's scripts share them and as `docs/scripts.md`'s rule names them, after
   the entry and the actor that first runs them: in the city the walk off down six tiles (the player, the Musharna and
   both Machamp) and the turn to face the men (the player and the Musharna); in the house the walk below the table and
   the step onto the door (the player and the Musharna). The numbering runs from `_1` wherever an actor has several.

**Not possible:** 4, the soft cry. No script command plays a cry at a lower volume: `PVPlay` and `PokemonVoicePlay`
take only the species and form and play at full volume (`script_command_sound.c`), and `FadeBgmVolume` reaches the
music only. The Musharna's cry stays the normal one; a soft one would need a new script command in Gauntlet's own C.

**Amended in the spec (the user's decisions of 2026-12-01):** 9, the props' time-of-day animation is among the forced
reads, because Aspertia's sky is a prop with a night animation; 10, the Musharna cries in the house and again as it is
carried off on a refusal (story 16 and Sound); 11, the Machamp appear on the ball's sound and their cries with no ball
drawn, and "show the balls opening" is carried forward as an open note.

**Left as it is, as the review said:** the men walk off on a refusal too, which keeps them from standing alone at the
rail; Dad's movements are named `_Npc1`, as the rule says for a model with no name, until this ticket names his
sprite; `GauntletNight_IsForced` reads the save through the global instance, which keeps each hook one line; and
`LoadAspertiaCitySpawnInfo` keeps the game's name with a `// Gauntlet:` comment, under the thin-hook rule. The doormat
sound stays for the vanilla reason in 3.

Checked: both builds (with and without `--skip-recruitment-scene`) with the stage and reachability checks, every file
compiled with no warnings, check_style and clang-format on `zone_spawn.c`, and every test of `tools/gauntlet`.

**For the user to look at in the emulator because of these fixes:**

- The door: in the city the screen fades in on the closed door, which opens with its sound, the player steps out and
  aside, the Musharna follows, and the door closes with its sound. Whether the player shows for a frame on the door's
  tile before it opens, and whether the doormat sound in the house and the door's sound outside sit well together.
- The cry: the Musharna's cry in the house is the normal one, not soft (above).
- The second man's look: he steps round to the Musharna's right for "That's the one" and stays turned to it, and his
  balloon points at him there; he and the Machamp at the player's right don't overlap on a refusal.
- The bedroom after the scene: it fades in with control and no message.
