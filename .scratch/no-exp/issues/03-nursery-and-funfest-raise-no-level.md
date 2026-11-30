# 03: The Join Avenue Nursery and Funfest missions raise no level

**What to build:** Turn off the two places outside battle that raise a level by setting EXP. The Join Avenue Nursery's
script command that raises a Pokémon's level (`ScriptCommand_JoinAvenue_RaiseLevel` today) still reads its arguments,
then always gives the result it gives a Pokémon at level 100 (FALSE in its variable) and changes nothing. A Funfest
battle mission's party level boost (`FunfestMissionGimmick_BoostPartyLevels` today) does nothing. In-place edits with a
`// Gauntlet:` comment saying why. The spec is `.scratch/no-exp/spec.md` (user stories 17 and 18).

**Blocked by:** none.

**Status:** resolved

- [x] The Nursery's command reads all its arguments, so the script stays in step, sets its variable to FALSE and
      changes no Pokémon.
- [x] The Funfest boost changes no Pokémon.
- [x] What the edits leave unused still compiles with no warning.
- [x] The edited files pass `tools/decomp/check_style.py` and `clang-format`, and their objects build with no warning.

Checked by reading the code: reaching either in play takes too much setting up.

## Comments

**2026-11-30, agent.** Built on `gauntlet` (`93311fd800`, comment reworded in `348d35d8f8`). The Nursery's command reads its three arguments and sets FALSE; it no longer records the Nursery's activity either. The shop script (`global_join_avenue_shop.s`) then shows message 169, which is empty, and returns before charging the player. The Funfest boost's body is gone, with the three includes only it used. Checked by reading the code, as the ticket says; the full build and `compile_all.py` give no warning.
