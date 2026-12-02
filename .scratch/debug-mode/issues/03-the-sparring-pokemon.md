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
- [ ] The new test passes: six NPCs with six different sprites and no warps; a question before anything else; no
      battle on No; exactly one no-whiteout trainer battle against the Sparring slot on Yes; a heal after the battle
      on both outcomes; no defeated flag set, no map change and no Pokémon given; six different sets.
- [ ] The three tests that play a new game pass unedited, the build has no compiler warnings and both of its checks
      pass.
