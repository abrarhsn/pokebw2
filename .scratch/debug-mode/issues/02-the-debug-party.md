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

- [ ] A Debug mode game's party is the six species in the spec's order, all at level 50, and holds no starter.
- [ ] Each one's summary shows its set's four moves with full PP, its item, its ability and its nature.
- [ ] Each one's stats are those of its set at level 50 with its EVs and every IV 31.
- [ ] Nidoking has Sheer Force.
- [ ] Flygon knows Fly in place of Fire Punch, and can fly from the island to a city.
- [ ] A normal new game still has the placeholder party, and the three tests that play a new game pass unedited.
- [ ] The build has no compiler warnings and both of its checks pass.
