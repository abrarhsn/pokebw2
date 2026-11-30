# 03: The Join Avenue Nursery and Funfest missions raise no level

**What to build:** Turn off the two places outside battle that raise a level by setting EXP. The Join Avenue Nursery's
script command that raises a Pokémon's level (`ScriptCommand_JoinAvenue_RaiseLevel` today) still reads its arguments,
then always gives the result it gives a Pokémon at level 100 (FALSE in its variable) and changes nothing. A Funfest
battle mission's party level boost (`FunfestMissionGimmick_BoostPartyLevels` today) does nothing. In-place edits with a
`// Gauntlet:` comment saying why. The spec is `.scratch/no-exp/spec.md` (user stories 17 and 18).

**Blocked by:** none.

**Status:** ready-for-agent

- [ ] The Nursery's command reads all its arguments, so the script stays in step, sets its variable to FALSE and
      changes no Pokémon.
- [ ] The Funfest boost changes no Pokémon.
- [ ] What the edits leave unused still compiles with no warning.
- [ ] The edited files pass `tools/decomp/check_style.py` and `clang-format`, and their objects build with no warning.

Checked by reading the code: reaching either in play takes too much setting up.
