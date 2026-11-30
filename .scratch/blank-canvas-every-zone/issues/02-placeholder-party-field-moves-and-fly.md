# 02: The placeholder party can Fly anywhere, Surf, climb waterfalls, Dive and push boulders

**What to build:** From the first step of a new game the player can reach any Fly destination and cross water. The
three placeholder starters know Fly, Surf, Waterfall, Strength and Dive between them, and all 24 Fly destinations of
Black 2 are unlocked. The engine unlocks 18 of them when the player arrives; the other six (Castelia City, Driftveil
City, Opelucid City, Lacunosa Town, Virbank City and Victory Road) were only ever unlocked by scripts.

This goes in the new-game setup script's placeholder starting state, beside the starters and the Running Shoes, and
is marked as a placeholder like them: the real starting party, the key-item field moves and the free-flight Fly
replace it later. Each destination is unlocked by setting its arrival flag by name. The engine's mode that makes all
85 places of the town map flyable, routes and dungeons included, was considered and not chosen.

Until ticket 05 lands, flying out of Aspertia puts the player in zones that are still vanilla.

**Blocked by:** None (can start immediately).

**Status:** ready-for-agent

- [ ] On a new game the party's three starters know Fly, Surf, Waterfall, Strength and Dive between them.
- [ ] All 24 Fly destinations can be chosen on the town map from the first step.
- [ ] The flags are set by name in the placeholder starting state, with a comment saying what they are for and that
      they are a placeholder.
- [ ] Nothing else of the new game changes: the starters, their level, the Running Shoes, the money.
- [ ] The branch builds.

**For the user to confirm in the emulator**, from a new game:

- [ ] The party menu offers Fly, and the town map shows every destination as selectable.
- [ ] Flying to Castelia City works.
- [ ] Surf starts from the party menu or by facing water.
