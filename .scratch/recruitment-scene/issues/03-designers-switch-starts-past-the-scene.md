# 03: The designer's switch starts a new game past the scene

**What to build:** The designer starts a new game for every change tried in the emulator, and the Recruitment scene
would stand in front of each one. A flag of the configure step, which `./melon-run.sh` passes through as it does
every other, builds a ROM whose new game starts in the bedroom with control, in exactly the state the scene leaves
behind: the scene's state at "went willingly", nothing of the scene left in the house or the city, the real clock.
The flag is off by default, so a ROM built without it plays the scene. There is no skip inside the game.

"Exactly the state the scene leaves" is the point: one state to keep right, and testing past the scene sees what a
player sees. As tickets 04 to 07 add flags and actors to the scene, whatever the scene's end sets, the switch sets
too, from the same place, so the two cannot drift apart.

**Blocked by:** 02.

**Status:** ready-for-agent

- [x] The configure step accepts the flag and rejects nothing it accepted before.
- [x] A ROM built with the flag starts a new game in the bedroom with control, the scene's state at "went willingly".
- [x] A ROM built without the flag plays the scene, and the two builds do not overwrite each other's meaning: which
      one a ROM is can be told from how it was built.
- [x] What the scene's end sets and what the switch sets come from one place.
- [x] The built-data test of ticket 02 still passes on the default build.
- [x] The run script's own help says the flag exists and what it is for.
- [x] The branch builds with no compiler warnings, with the flag and without it.

**For the user to confirm in the emulator:**

- [ ] `./melon-run.sh` with the flag: after the name entry, the bedroom, with control at once.
- [ ] `./melon-run.sh` without it: the scene plays.

## Comments

### 2026-12-01, the implementer of ticket 03

Built on branch `rs-03`:

- **The flag** is `configure.py --skip-recruitment-scene`, off by default. It reaches only the scripts, as the define
  `GAUNTLET_SKIP_RECRUITMENT_SCENE` on every assembled script, so the C keeps its defines and does not compile again
  when the switch changes. build.ninja's rule that configures again keeps it, as it keeps `--bugfix` and `--shift`, so
  which ROM is which is read from how it was built; configure's last line says so too. `./melon-run.sh` passes it on
  like any flag, and since each run configures again with only the flags it is given, a run without it plays the scene.
  Its `--help` says what the switch is for; `docs/building.md`, `docs/scripts.md` and `docs/stages.md` mention it.
- **The end state** is the macro `RecruitmentSceneEndState outcome` of `include/asm/gauntlet_recruitment_scene.inc`,
  which includes the scene's constants and needs `asm/field_script.inc` included first. It writes the outcome today;
  the house's and the city's tickets add one `FlagSet` per actor's hide flag inside it, after the outcome, as its
  comment says. The city's part ends with `RecruitmentSceneEndState RECRUITMENT_SCENE_WENT_WILLINGLY` (ticket 05 gives
  it the answer's outcome), and `NewGame_Global_GauntletRecruitmentScene` in `global_new_game.s` expands the same macro
  with "went willingly" under `#ifdef GAUNTLET_SKIP_RECRUITMENT_SCENE`, and sets the scene to be played otherwise.
- **The test**: `test_recruitment_scene.py` reads the switch from build.ninja (`built_past_the_scene`, with two tests
  on made-up files). On a default build it runs as before. On the switch's build the two tests about the new game
  starting the scene are skipped, the scene's ways through are played from its start (its scripts are still built),
  and `PastTheScene` checks that the new game is in the house with no script starting, the player gone willingly, every
  NPC of the house and the city hidden, and that playing the scene on top of that new game, every way without an answer
  or with yes, changes no saved work and no flag: a flag set by the scene's end alone, outside the macro, fails it
  (tried with one `FlagSet` added to the city's part, then removed).
- **Checked**: built once with the flag and once without; on both the stage check (615 blank canvases) and the
  reachability check (476 reached, 139 listed) pass and all `tools/gauntlet` tests pass (117, 2 skipped with the flag,
  4 without). `compile_all.py --version b2_us` compiles 1794 of 1794 with no warnings; the switch changes no C. The
  worktree is left configured without the flag.

For the user to look at in the emulator: `./melon-run.sh --skip-recruitment-scene` should fade in on the bedroom after
the name entry with control at once and no placeholder line; `./melon-run.sh` alone should play the scene's three
placeholder lines as before.
