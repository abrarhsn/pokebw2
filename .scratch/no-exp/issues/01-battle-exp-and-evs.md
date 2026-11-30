# 01: Battles give no EXP and no EVs

**What to build:** Cut battle growth where a knockout is turned into it: the battle server's step that runs for each
fainted opponent on the far side (`ServerControl_GainExpFromFainted` today). It still sends the C-Gear's defeat beacon
for a wild battle, then returns FALSE (no EXP given) before the step that computes each Pokémon's EXP and EVs
(`AddExpAndEVs`) and the step that sends the EXP message, the EV award and the EXP bar fill (`ServerControl_GiveExp`).
The check that turns EXP on for a battle (`IsExpGainEnabled`) is not touched, since it also starts the wild victory
music and marks each fainted Pokémon handled. An in-place edit with a `// Gauntlet:` comment saying why. The spec is
`.scratch/no-exp/spec.md` (user stories 1 to 12 and 22).

**Blocked by:** none.

**Status:** ready-for-agent

- [ ] The step returns before computing or giving EXP and EVs, and still sends the defeat beacon in a wild battle.
- [ ] `IsExpGainEnabled` and the victory music's start are unchanged.
- [ ] The functions the cut leaves unused still compile with no warning (no unused static, no unused variable).
- [ ] The edited file passes `tools/decomp/check_style.py` and `clang-format`, and its object builds with no warning.

**For the user to confirm in the emulator** (on the vanilla save, `./melon-run.sh --black --save ...`):

- [ ] A wild battle shows no EXP message, the EXP bar does not move, and the victory music plays.
- [ ] A trainer battle with an Exp. Share holder in the party gives no one EXP.
- [ ] After both battles, the summary's EXP and EVs are unchanged.
- [ ] A Rare Candy still raises a level.
