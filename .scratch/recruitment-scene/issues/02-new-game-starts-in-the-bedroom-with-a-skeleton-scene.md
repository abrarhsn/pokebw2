# 02: A new game starts in the bedroom and plays a skeleton of the scene

**What to build:** The Recruitment scene's whole shape, end to end, with nothing in it yet. After the New game
opening the screen fades in on the bedroom of the player's house, not outdoors, and the player has no control. A
scene of three parts runs by itself, each part showing one placeholder line so that it can be seen: the house's part,
which ends by changing the map to the tile outside the front door; the city's part, which ends by fading to black and
changing the map back; and the bedroom's arrival, which fades in and gives control. From then on the game is as it is
today: the placeholder party, the Running Shoes, the field moves, every Fly destination, the whole world open. The
scene never starts again on that save.

One saved work of Gauntlet's holds the scene's state, with four values: not in play, to be played, went willingly,
taken by force. The new game's setup sets it to "to be played", the house starts the scene on that value and on no
other, and the city's part writes the outcome before the last map change. The skeleton always writes "went
willingly"; ticket 05 adds the answer.

The automated test on the built data starts here, beside the new game's own test and in its manner: it reads the
built scripts and events, needs a build and skips without one. The tools that assume the old start (the reachability
check's starting zone, the new game's test) follow the new one, and the documents that say where a new game starts
are brought up to date.

The spec has the decisions (`.scratch/recruitment-scene/spec.md`): where the scene sits, what starts it, and the three
scripts over two map changes. Its notes list one thing to watch here: that the house's script starts on the first
field of a new game before the player can move.

**Blocked by:** None (can start immediately).

**Status:** ready-for-human

- [ ] A new game fades in on the bedroom of the player's house with the player unable to move.
- [ ] The three parts play in order, each with its placeholder line, across both map changes, and end with control in
      the bedroom.
- [x] The scene's state is "to be played" after the new game's setup and "went willingly" after the scene.
- [ ] Leaving the house and coming back, and saving, resetting and continuing, do not start the scene again.
- [x] A save whose state is "not in play" never starts the scene.
- [x] The placeholder starting state is unchanged, and the new game's existing test passes.
- [x] The new test passes: the new game leaves the scene to be played, the house starts it on that state only, and
      every way through the scene's scripts ends with it marked as played.
- [x] The stage check and the reachability check pass, and the branch builds with no compiler warnings.
- [x] The documents say that a new game starts in the bedroom and name Gauntlet's new saved work.

**For the user to confirm in the emulator**, from a new game:

- [ ] After the name entry the bedroom fades in, and the buttons move nothing until the scene is over.
- [ ] The three placeholder lines appear, in the house, outside the front door and not again.
- [ ] Control comes back in the bedroom, the party and the town map are as before, and walking out and back in starts
      nothing.
- [ ] Saving, resetting and continuing returns to the same place with the scene still over.

## Comments

### 2026-12-01, the implementer of ticket 02

Built on branch `rs-02`:

- **The saved work** `EVENT_WORK_GAUNTLET_RECRUITMENT_SCENE` (0x4053, renamed in `generated/vars.txt` after searching
  the tree for any use by name or number), with its four values in `include/constants/gauntlet_recruitment_scene.h`:
  `RECRUITMENT_SCENE_NOT_IN_PLAY` 0, `_TO_BE_PLAYED` 1, `_WENT_WILLINGLY` 2, `_TAKEN_BY_FORCE` 3. Scripts include the
  header themselves (`field_script.inc` is generated, so it is not added there); C can include it too.
- **The new game's setup** calls `NewGame_Global_GauntletRecruitmentScene` (`global_new_game.s`), which sets the work to
  be played. Ticket 03's switch can change that one routine.
- **The start**: `LoadAspertiaCitySpawnInfo` (`system/zone/zone_spawn.c`, a `// Gauntlet:` line) puts the player in
  `ZONE_ASPERTIA_CITY_2` at (14, 0, 3) facing up, where vanilla's opening put them. `reachability_check.START` follows,
  and its tests' made-up game takes its start from there.
- **The three scripts**: `GauntletAspertiaCity2_Init_RecruitmentScene` (the house's part, started by the house's map
  script condition on value 1, in both `res/field/events/aspertia_city_2.json` and `init_gauntlet_aspertia_city_2.s`),
  which reserves `GauntletAspertiaCity_Event_RecruitmentScene` and changes the map to (47, 1, 762) facing down; the
  city's part, which fades in, writes "went willingly", reserves `GauntletAspertiaCity2_Event_ArriveAfterRecruitmentScene`
  and changes the map back to the bedroom tile; and the arrival, which fades in and gives control. Each shows one
  placeholder line from the zone's Gauntlet text bank. No flags were reserved and no events added: the skeleton has no
  actors.
- **The test**, `tools/gauntlet/test_recruitment_scene.py`, plays a new game on the built data: the setup script, then
  the field of `reachability_check.START`, running a reserved script first and otherwise the map script condition that
  holds, following every branch (a yes or no question both ways, comparisons on unknown values both ways) until no
  script starts. It checks that the setup leaves the scene to be played; that the house, and no zone of the scene, starts
  it on any other value; that the first script of a new game is the scene's; that every way ends in the house, through
  the city, with an outcome and nothing reserved; that an answer, where one is given, records its outcome (`YES` went
  willingly, `NO` taken by force: ticket 05's to make bite, by asserting both answers occur); that every NPC of the
  house and the city has a hide flag set at the end (ticket 04 onwards); and that the scene starts again in neither zone.
  The walk does not follow `RTCallGlobal`, `RTCall` or `WorkSet`/`WorkAdd` on a saved work, and fails loudly on them.
- **Checked**: `ninja` builds with the stage check (615 blank canvases) and the reachability check (476 reached, 139
  listed) passing; `compile_all.py --version b2_us` compiles 1794 of 1794 with no warnings; all 111 tests of
  `tools/gauntlet` pass, the new game's own among them. `docs/stages.md` and `docs/scripts.md` say where a new game
  starts and name the work.

For the user to look at in the emulator: that the house's script starts on the first field before the buttons move
anything (the spec's one thing to watch; the field checks a reserved script and the map script conditions before it
reads input, so it should); that the city's arrival tile outside the door is right at height 1 (the door's warp is
there at that height); and that the placeholder lines fit their boxes.
