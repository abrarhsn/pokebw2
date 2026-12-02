# 03: The Sparring Pokémon

**What to build:** Something to fight on the Debug island, over and over. Six Sparring Pokémon stand still in a row a
few tiles in front of where a Debug mode game starts, facing the player, each with its species' field sprite:
Arcanine, Nidoking, Milotic, Flygon, Snorlax and Sableye. Talking to one plays its cry and asks "Fight …?", naming
the species, with Yes and No. No ends it with nothing changed. Yes starts a battle against that one Pokémon at level
50 with its full set, built from the same table as the debug party; the Sparring Flygon keeps Fire Punch. The
opponent chooses its moves as the game's strongest trainers do, and cannot be caught or run from.

After the battle, won or lost, the whole party is healed (HP, status and PP) with no animation, and the player stands
where they stood. A loss is not a Whiteout: no message, no Pokémon Center. The Sparring Pokémon stays in its place
and can be fought again at once, any number of times. The battles give no EXP, no EVs and no money.

In the engine's terms each fight is a trainer battle with the no-whiteout flag, against one unused trainer slot
renamed as Gauntlet's and named "Sparring", with a neutral class and no prize money. The script says which of the six
is fought, and Gauntlet's battle module, which already replaces a party for the Recruitment scene, builds the
opponent's one Pokémon from the table in place of the slot's stand-in party. The script sets and checks no defeated
flag. The battle opens as a trainer battle does, with a trainer sprite and "… would like to battle!", which the user
accepted.

A new automated test beside the ones that play a new game, in their style, reads the island's built events and plays
its built scripts along every branch. The spec says what it checks and what stays on the hand checklist
(`.scratch/debug-mode/spec.md`, testing decisions).

**Blocked by:** 02.

**Status:** ready-for-agent

- [ ] Six Sparring Pokémon stand in a row in front of the start, each with its own species' sprite, and the island
      has no other event.
- [ ] Talking to one plays its cry and asks "Fight …?" with its name; No starts nothing.
- [ ] Yes starts a battle against that species at level 50, with its set's moves, item, ability, nature and EVs.
- [ ] The opponent cannot be caught or run from.
- [ ] After a win the party is fully healed and the same Sparring Pokémon can be fought again at once.
- [ ] After a loss the player is on the same tile, healed, with no whiteout.
- [ ] No EXP, no level up and no money after a win.
- [x] The new test passes: six NPCs with six different sprites and no warps; a question before anything else; no
      battle on No; exactly one no-whiteout trainer battle against the Sparring slot on Yes; a heal after the battle
      on both outcomes; no defeated flag set, no map change and no Pokémon given; six different sets.
- [x] The three tests that play a new game pass unedited, the build has no compiler warnings and both of its checks
      pass.

## Comments

**2026-12-02, built.** The island's events are six NPCs, Arcanine, Nidoking, Milotic, Flygon, Snorlax and Sableye, each
with its `OBJ_CODE_POKEMON_*` sprite, standing still with no hide flag on row 17, every other tile from 11 to 21, three
tiles ahead of the start (16, 20), facing down toward it. Each runs its own entry of `gauntlet_debug_island.s`.

How the script chooses the set: each entry puts its set's index (`DEBUG_SET_*`) and its species in the script's own
variables 0x8000 and 0x8001 and jumps to one shared script, which plays the cry (`PVPlay 0x8001`), names the species
(`WordSetPokemonSpecies 0, 0x8001`, text "Fight {0101:0}?") and asks yes or no. On Yes it copies the index into a new
saved work of Gauntlet's, `EVENT_WORK_GAUNTLET_SPARRING_SET` (0x4055, renamed from an unused one after the same search
as the earlier works: no use by name, hex or decimal), then `CallTrainerBattle TRAINER_GAUNTLET_SPARRING, 0, 1`,
`CallTrainerBattleEnd`, `PokemonPartyRecoverAll`. No defeated flag is set or checked anywhere. In C, the setup hook in
`EventTrainerBattleCall_Create` now asks `GauntletBattle_SetParties` (it was `GauntletBattle_SetPlayerParty`; one hook
now covers both sides), which for the Sparring trainer reads the work and puts one Pokémon from
`GauntletBattle_NewDebugSetPkm` in the trainer's party in place of the stand-in. The player's party is copied back as
it is after any battle, and the script heals it. A loss with flag 1 skips the whiteout event and reopens the field
(`BATTLE_CALL_STEP_OPEN_FIELD`, `noBlackout`), so the script carries on, on the same tile. I read that in the code; it
has not been run.

The trainer slot `TRAINER_NO_DATA_617` is now `TRAINER_GAUNTLET_SPARRING` (`rename_constant.py`,
`res/trainers/data/gauntlet_sparring.json`): named "Sparring", class Ace Trainer (male), single battle, no items, money
0, no reward, the Champion's AI flags (basic, attack evaluation, expert), and a stand-in party of one level 50
Arcanine. I chose Ace Trainer as the neutral class because it has a real sprite. The unused "Pokémon Trainer" classes
(`PKMN_TRAINER_M_104`…) have no sprite of their own in `res/trainers/sprites`. Its lose message is "...".

Tests: the new `test_sparring_pokemon` (16 tests) reads the island's built events and plays each NPC's built script
along every way, the battle both won and lost. It checks:
- six NPCs with six different Pokémon sprites, and no warps, signs or triggers;
- the cry and the named question before anything else happens;
- no battle and no heal on No;
- exactly one no-whiteout battle against the Sparring slot on Yes;
- a heal after `CallTrainerBattleEnd` whether the battle is won or lost;
- no flag set or reset, no map change, no actor created or deleted, and no Pokémon given;
- each NPC's set is its own species', and the six sets are all different;
- the slot's data.

Compiling the battle C with clang, it checks that each set becomes the opponent's one Pokémon with the full set
(Flygon keeping Fire Punch), that the player's party is left alone and copied back, and that other trainers are
untouched. `test_debug_mode`'s island test now allows the NPCs, and its stubs gained the event work. All 223 tests of
`tools/gauntlet` pass, the three new-game tests unedited. `compile_all.py` shows no warnings.

For the user to check in `./melon-run.sh` (New Game, Yes):
1. The six stand in a row ahead of the start, facing the player, each with its own species' sprite; the big sprites
   (Snorlax, Milotic) don't overlap each other.
2. Talking to one plays its cry and shows "Fight Arcanine?" (and so on) with Yes and No; No ends it.
3. Yes opens as a trainer battle ("Ace Trainer Sparring would like to battle!"). The opponent is that species at level
   50, with its item and ability working (Intimidate on entry, Leftovers, Life Orb recoil) and the set's moves.
4. It can't be caught (no Poké Ball use in a trainer battle) or run from.
5. After a win: the party is fully healed, with no EXP, no level up and no money, and the same one can be fought again
   at once.
6. After a loss: no whiteout message, no Pokémon Center, no money taken, the same tile, the party healed.

Review, 2026-12-02: `adjustPkmLvForChallengeKeys` runs after `GauntletBattle_SetParties` and moves the opponent's
levels (parties 1 and 3, never the player's) by the zone's `easy_level` in Challenge or Easy Mode, so a Sparring
Pokémon could have been level 45 or 55 in such a save. The Debug island's `easy_level` is now 0, which exempts it
with data alone; the Recruitment scene's Musharna is the player's side, which the adjustment never touches. A set
read from the save out of range now falls back to the first. A loss takes no money: the trainer battle's exit
skips its loss-money step under `BATTLE_SETUP_FLAG_NO_BLACKOUT`, and that step's `CalculationLossMoney` is the only
writer of `lossMoney`, which starts each battle at 0, so the battle's `moneyChange` on a loss is 0. Item 15 of the
spec's checklist now names it.
