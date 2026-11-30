# 02: A new game starts with free control in Aspertia

**What to build:** After the title, Juniper's speech, the name entries, the season banner and the fly-over, which all
stay vanilla, the player stands outdoors in Aspertia and can move at once. No phone call, no mother, no warp into the
house. The player starts with the placeholder starting state: Snivy, Tepig and Oshawott at level 5, the Running Shoes,
and the menu's Pokémon entry. The town itself is still vanilla after this ticket, so its NPCs and triggers are still
there; they go in tickets 06 to 08.

The new game's first-field event stops starting Aspertia's two opening scripts, and the starting state is written in
the new-game setup script that already runs before the first map load. The spawn point does not change.

**Blocked by:** 01.

**Status:** ready-for-agent

- [ ] The new game's first-field event no longer starts the two opening scripts of Aspertia.
- [ ] The new-game setup script gives the three starters at level 5 and the Running Shoes, and turns on the menu's
      Pokémon entry.
- [ ] The starting state is marked as a placeholder where it is written.
- [ ] The menu's Pokédex entry stays off, and the vanilla 3,000 money, X-Transceiver and Pal Pad are unchanged.
- [ ] The spawn point is unchanged: outdoors in Aspertia, at the zone's fly position.
- [ ] What clears the actor flag that the first-field event sets on the player just before the removed calls is
      traced, and the player is not left unable to move.
- [ ] The branch builds.

**For the user to confirm in the emulator:**

- [ ] After the fly-over, the player stands in Aspertia and can walk, with no cutscene.
- [ ] The party holds Snivy, Tepig and Oshawott at level 5.
- [ ] The player can run.
- [ ] The menu shows the Pokémon entry and no Pokédex entry.
- [ ] Saving, resetting and continuing returns to the same place.
