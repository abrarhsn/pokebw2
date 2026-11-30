# 01: Battles give no EXP and no EVs

**What to build:** Cut battle growth where a knockout is turned into it: the battle server's step that runs for each
fainted opponent on the far side (`ServerControl_GainExpFromFainted` today). It still sends the C-Gear's defeat beacon
for a wild battle, then returns FALSE (no EXP given) before the step that computes each Pokémon's EXP and EVs
(`AddExpAndEVs`) and the step that sends the EXP message, the EV award and the EXP bar fill (`ServerControl_GiveExp`).
The check that turns EXP on for a battle (`IsExpGainEnabled`) is not touched, since it also starts the wild victory
music and marks each fainted Pokémon handled. An in-place edit with a `// Gauntlet:` comment saying why. The spec is
`.scratch/no-exp/spec.md` (user stories 1 to 12 and 22).

**Blocked by:** none.

**Status:** resolved

- [x] The step returns before computing or giving EXP and EVs, and still sends the defeat beacon in a wild battle.
- [x] `IsExpGainEnabled` and the victory music's start are unchanged.
- [x] The functions the cut leaves unused still compile with no warning (no unused static, no unused variable).
- [x] The edited file passes `tools/decomp/check_style.py` and `clang-format`, and its object builds with no warning.

**For the user to confirm in the emulator** (on the vanilla save, `./melon-run.sh --black --save ...`):

- [x] A wild battle shows no EXP message, the EXP bar does not move, and the victory music plays.
- [x] A trainer battle with an Exp. Share holder in the party gives no one EXP.
- [x] After both battles, the summary's EXP and EVs are unchanged.
- [x] A Rare Candy still raises a level.

## Comments

**2026-11-30, agent.** Built on `gauntlet` (`e569f18c21`, comment reworded in `348d35d8f8`). `ServerControl_GainExpFromFainted` sends the defeat beacon in a wild battle and returns FALSE; `AddExpAndEVs` and `ServerControl_GiveExp` stay in place, uncalled, so merges from `main` stay small. The full build and `compile_all.py` (1792 files) give no warning. The emulator checks above are left for the user.

**2026-11-30, user.** Confirmed in the emulator: every check above holds.
