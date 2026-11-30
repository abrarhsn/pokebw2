# 09: Stage 1 passes as a whole

**What to build:** The blank canvas is finished and stays finished. The stage check runs in the build and passes for
Stage 1, so a stage that leaks or keeps vanilla content stops the build from now on. The spec's whole checklist is
played through in one sitting, from a new game. The steps for making a stage a blank canvas are written down, so that
the next stage follows them. Each open note of the spec is settled or carried forward.

**Blocked by:** 04, 06, 07, 08.

**Status:** resolved

- [x] The build runs the stage check, and it passes for Stage 1.
- [x] A stage that fails the check stops the build.
- [x] The steps for making a stage a blank canvas are written in the repository's documentation: declaring the stage,
      disconnecting its zones, what to keep in a Pokémon Center, blocking the exit, and running the check.
- [x] Each item under the spec's Further Notes is marked as settled, with what was found, or recorded as still open.
- [x] `main` still builds with both SHA1s matching.

**For the user to confirm in the emulator**, from a new game on the `gauntlet` branch:

- [x] A new game reaches free control standing in Aspertia, with no cutscene after the fly-over.
- [x] The party holds the three starters, the player can run, and the menu shows the Pokémon entry.
- [x] Every building of the stage can be entered and left.
- [x] Walking the whole of each of the twelve zones starts nothing vanilla.
- [x] The nurse heals the party and the PC works.
- [x] The gate's NPC blocks the door to Route 19 and says its line.
- [x] Route 19 cannot be reached on foot around the gate.
- [x] Saving, resetting and continuing returns to the same place.

## Comments

**2026-11-30, agent.** Built on `gauntlet`.

- **The build runs the stage check.** `configure.py` adds an edge that runs `tools/gauntlet/stage_check.py --stamp
  build/stages.ok`, and the ROM depends on the stamp (`STAGES_OK`). Its inputs are everything the check reads: the
  stages and the allowed global scripts (`res/gauntlet/`), every zone's header and events (a stage may list any zone),
  the Gauntlet and global script files, the constant lists, and the check's own modules. Adding a file under
  `res/gauntlet/` reconfigures the build, as the other data folders do. With `--stamp`, a pass writes the stamp and
  prints nothing, and a failure removes it and prints the check's list. Two new tests cover the stamp mode
  (`tools.gauntlet.test_stage_check`, 19 tests, all passing).
- **It passes for Stage 1.** `python3 configure.py && ninja` ran "Checking the Gauntlet stages", wrote the stamp and
  built the ROM.
- **A failing stage stops the build.** As a trial, `aspertia_city_3.json`'s text bank was set back to
  `SCRIPT_TEXT_ASPERTIA_CITY_3`. `ninja build/pokeblack2_us.nds`, the target `melon-run.sh` builds, stopped with:

      FAILED: [code=1] build/stages.ok
      Aspertia, ZONE_ASPERTIA_CITY_3:
          vanilla text bank: the header names SCRIPT_TEXT_ASPERTIA_CITY_3, not SCRIPT_TEXT_GAUNTLET_ASPERTIA_CITY_3
      1 problem in 1 zone
      ninja: build stopped: subcommand failed.

  The ROM was not rebuilt (its time didn't change), and `melon-run.sh`, which runs under `set -e`, would not open it.
  The header was restored, and the next `ninja` rebuilt the ROM.
- **The steps** are `docs/stages.md`, the branch's own document, which `AGENTS.md`, `docs/scripts.md` and
  `docs/data.md` point to. In order: declare the stage, run the check by hand, disconnect the zones (and decide their
  gimmicks), keep the Pokémon Center's nurse and PC, block the exit, look for scripts started by number, check the
  borders on foot, then build and play. It also says what a blank canvas keeps on purpose (the maps' tiles, the
  Medal Rally plugin, the story's flags), and that the build stops on a declared stage that isn't finished, so a
  declaration goes in the same commit as its disconnected zones.
- **The Further Notes** of the spec are each marked settled, with the ticket that settled them, or still open. Still
  open: story 30 (an unlisted script or text file is left out without a word; no ticket built that check), the
  post-credits ending's call to Aspertia City's script 0x20 once a stage after the League exists, the story's
  vanilla flags beyond Stage 1, and Aspertia City's gimmick, which is the user's to decide. The maps' tiles and the
  placeholder starters' side effects are recorded there too.
- **`main`** is unchanged by this ticket, and by the branch: nothing was pushed to it, and `origin/main` (`d2cde5a8c8`)
  has nothing new to merge. The main checkout, on `main` at `dc6238e020`, has both versions' SHA1 stamps
  (`build/b2_us/stamps/rom.ok`, `build/w2_us/stamps/rom.ok`) dated 11:17, after that commit's 10:31. It was not rebuilt
  here, since other sessions use that checkout.

The tools' tests pass (`unittest discover -s tools`), except `tools.build.test_restore_dsprot_veneers`, which fails to
import from the repository's root because it imports its module by bare name. It passes when run from
`tools/build/`, no workflow runs it, and this ticket doesn't touch it.

Left for the user: the emulator checklist above, played through in one sitting from a new game.

**2026-11-30, user.** Confirmed in the emulator, on the ROM of `7b30807397`, from a new game, that Stage 1 works as
intended: the whole checklist above passes.
