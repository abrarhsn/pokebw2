# 02: The debug party

**What to build:** A Debug mode game starts with a party the designer can fight with. In place of the placeholder
party that ticket 01 left, the player has six Pokémon at level 50: Arcanine, Nidoking, Milotic, Flygon, Snorlax and
Sableye, each with its set's four moves, held item, ability, nature and EVs, every IV 31, full HP and PP. Nidoking's
Sheer Force is its hidden ability. Flygon knows Fly where its set has Fire Punch, and no other field move is taught.
A normal new game's party is untouched.

The six sets live in one table in Gauntlet's own C, which ticket 03 builds the Sparring Pokémon from, so the table
and the function that makes a Pokémon from one of its sets are written to serve both sides. The party is built in C
when a Debug mode game starts, since script commands cannot set a nature or EVs, and since one of the branch's tests
counts every Pokémon the new game's setup script gives.

The spec has the table of sets, word for word, and the reasons (`.scratch/debug-mode/spec.md`).

**Blocked by:** 01, including the user's look at the island.

**Status:** ready-for-agent

- [x] A Debug mode game's party is the six species in the spec's order, all at level 50, and holds no starter.
- [ ] Each one's summary shows its set's four moves with full PP, its item, its ability and its nature.
- [ ] Each one's stats are those of its set at level 50 with its EVs and every IV 31.
- [x] Nidoking has Sheer Force.
- [ ] Flygon knows Fly in place of Fire Punch, and can fly from the island to a city.
- [x] A normal new game still has the placeholder party, and the three tests that play a new game pass unedited.
- [x] The build has no compiler warnings and both of its checks pass.

## Comments

**2026-12-02, built (commit 7d4c538bd5).** The six sets are one table, `sDebugSets` in `src/gauntlet/gauntlet_battle.c`,
indexed by `DEBUG_SET_ARCANINE` to `DEBUG_SET_SABLEYE` (`constants/gauntlet_debug_mode.h`, usable from the island's
scripts), and `GauntletBattle_NewDebugSetPkm(set, trainerId, heapId)` makes a Pokémon of one: level 50, IVs packed all
31 at creation, the four moves by `PokemonParty_SetMove` (full PP), then `PKM_PARAM_ITEM`, `PKM_PARAM_ABILITY` (the
ability itself, not a slot) and `PKM_PARAM_HIDDEN_ABILITY`, `PKM_PARAM_NATURE`, the six EVs, and
`PokemonParty_RecalcStats`, which keeps the HP full. It is in ARM9 main, beside the Recruitment scene's Musharna, since
ticket 03 builds the opponent in the battle setup hook that file already has, and the first field reaches ARM9 main as
well. `GauntletDebugMode_GiveNewGameParty` (overlay 12) adds the six after the setup script, through the existing
`// Gauntlet:` hook in `FieldScript_CallPlayerInitSetup`, as the player's own (their ID and met data), Flygon getting
Fly in slot 3 where its set has Fire Punch; a normal game gets nothing from it. The starters moved out of the shared
start into `NewGame_Global_GauntletPlaceholderParty`, which only `NewGame_Global_Start` calls.

Surprises: Sableye's Prankster is a hidden ability too in this generation (its data lists Keen Eye and Stall, hidden
Prankster), so it gets the hidden mark as Nidoking's Sheer Force does; the spec names only Nidoking's, but the set is
built the same way and nothing in it changes. The table needed a zero-length `.rodata` range in ARM9 main's
`delinks.txt`: at `battle_setup.c`'s start, where the file's `.text` range was, dsd found a link-order cycle, so the
entry moved to the start of `ui_text_speed.c`'s, which builds. clang compiles the battle file for the test only with
`-D__thumb`, which takes `nitro/math.h`'s C inline in place of its ARM asm block.

Tests: `test_debug_mode` (23, from 18) compiles both Gauntlet files with clang, the Pokémon functions stubbed, and
checks each of the six sets against the spec's table (species, level, IVs, moves, item, ability and its hidden mark
against the species' data, nature, EVs, stats calculated last), that a Debug mode game gets the six in order as the
player's with Fly for Flygon's Fire Punch and no other field move, that a normal game gets none, and that the Debug
mode setup's built script gives no Pokémon and teaches no move. All 207 tests of `tools/gauntlet` pass, the three
new-game tests unedited, and `compile_all.py` shows no warnings.

For the user to check in `./melon-run.sh` (New Game, Yes):
1. The party is Arcanine, Nidoking, Milotic, Flygon, Snorlax and Sableye, all level 50, full HP, no starter.
2. Each one's summary shows its set's four moves with full PP, its item, ability and nature (Flygon: Outrage,
   Earthquake, U-turn, Fly).
3. The stats match the set at level 50 with its EVs and 31 IVs (for example Arcanine Adamant, 72 HP / 252 Atk / 8 SpD
   / 176 Spe; a calculator gives the figures).
4. Nidoking shows Sheer Force and Sableye Prankster.
5. Flygon can fly from the island to a city.
6. NO still gives the three starters.

Review, 2026-12-02: the normal setup's order is restored. Ticket 02 had moved Gauntlet's starting state (every Fly
destination, the Running Shoes, the menu's Pokémon entry) into the shared start, before the starters; now
`NewGame_Global_CommonStart` holds only vanilla's hidden actors and survey answers and the money, and both setups
call `NewGame_Global_GauntletStartingState` after it, the normal one after the placeholder party as before.
