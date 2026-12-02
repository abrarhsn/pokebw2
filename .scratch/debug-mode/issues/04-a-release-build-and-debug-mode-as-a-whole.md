# 04: A release build, and Debug mode as a whole

**What to build:** Two things that close Debug mode out.

A build for players does not ask the question. One option of the build, named for what it does and off by default,
removes it: the intro goes from the fade in straight to the gender selector, as it did before Debug mode, and nothing
sets the Debug mode flag or leads to the Debug island. The option is kept across a reconfigure and passed on by the
emulator script, in the way the designer's switch that skips the scenes is, and the two are independent. The island's
zone and its files stay in the ROM, out of reach.

Then Debug mode is checked as a whole. The scripts' and the stages' documents say everything that was built: the
question, the flag, the island, the table of sets, the Sparring slot and the build option. The spec's hand checklist
of 18 items is run in the emulator by the user (`.scratch/debug-mode/spec.md`, testing decisions), and what it finds
is fixed here or written up as a ticket of its own.

**Blocked by:** 03.

**Status:** ready-for-agent

- [x] A ROM built with the option goes from New Game to the gender selector with no question, and plays the story as
      a ROM without Debug mode would.
- [x] A ROM built without the option asks the question, as tickets 01 to 03 left it.
- [x] The option survives a reconfigure and is passed on by the emulator script; the designer's switch still works
      with and without it.
- [x] Every automated test of the branch passes on a build with the option and on one without, each skipping only
      what its build cannot have.
- [ ] The scripts' and the stages' documents describe Debug mode as built, and the spec's status says so.
- [ ] The user has run the spec's checklist in the emulator, and every item passes or has a ticket.

## Comments

Built the build half in 6fcba87133. The option is `configure.py --no-debug-mode`, off by default. It compiles only
`src/demo/intro/intro_script.c` with `GAUNTLET_NO_DEBUG_MODE` (`GAUNTLET_NO_DEBUG_MODE_SOURCES` in `configure.py`, so toggling
it recompiles one file), whose `sScriptStart` is then the opening as it was before Debug mode: the fade-in with the
gender selector opening during it. No script of the intro then leads to `INTRO_SCRIPT_DEBUG_MODE`, so the result
`INTRO_RESULT_DEBUG_MODE` is never set, and with it the new game's proc never sets the flag and the first field never
reaches the island; nothing else needed the define. The island, its files, the Debug mode setup and the Sparring slot
stay in the ROM. The build's configure rule keeps the option (checked by touching `configure.py`: ninja reconfigured
with `--no-debug-mode`), and `melon-run.sh` passes it on as it does every flag; its help now names it.

`tools/gauntlet/test_no_debug_mode.py` compiles the intro's scripts with clang with and without the define, walks them
from the opening along every jump and both answers, and checks: without the option the opening asks, Yes ending in
Debug mode and No going on to the gender selector; with it the opening has one way through, with no message, question
or result, ending in a jump to the gender selector; no script leads to Debug mode; the option changes no other script;
and the built ROM's intro asks only when the build was configured without the option.

All tests of `tools/gauntlet` pass on three builds: `--no-debug-mode` (229, 5 skipped: the designer's switch's
`PastTheScene(s)` tests), `--no-debug-mode --skip-recruitment-scene` (4 skipped: the scenes' own tests for a build that
plays them) and the default (5 skipped, as on `--no-debug-mode`). No test skips for this option, since the island's
data and Gauntlet's C are in both. Both builds have no warnings, and `compile_all.py` shows none. The tree is back on
the default configuration.

`docs/scripts.md` and `docs/stages.md` now describe the option; the question, the flag, the island, the table of sets
and the Sparring slot with its saved work were described by tickets 01 to 03. The fifth criterion stays open for the
spec's Status line, which is left for the user, and the sixth for the spec's checklist of 18 items in the emulator,
item 18 being the release build: `./melon-run.sh --no-debug-mode`, New Game, then the gender selector with no question.

Review fixes, 2026-12-02: the setup scripts named by `SCRIPT_ID(...)` from the generated `constants/script_ids.h`
(the C compiles already wait on the generated headers); `GauntletDebugMode_IsOn` static; the Sparring set bounded
against `DEBUG_SET_COUNT`; the island's `easy_level` 0, so Challenge and Easy Mode leave the Sparring Pokémon at 50;
a comment on `BC_WF_ZONES` saying why the island there is harmless; one helper for a game start name in
`title_game_start.c` and one for replacing a battle party in `gauntlet_battle.c`;
`GAUNTLET_NO_DEBUG_MODE_SOURCES`; the normal setup's original order restored; the checklist's item 15 adding no
money taken after a loss, which the code confirms (ticket 03's Comments).
