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

**Status:** resolved

- [x] On a new game the party's three starters know Fly, Surf, Waterfall, Strength and Dive between them.
- [x] All 24 Fly destinations can be chosen on the town map from the first step.
- [x] The flags are set by name in the placeholder starting state, with a comment saying what they are for and that
      they are a placeholder.
- [x] Nothing else of the new game changes: the starters, their level, the Running Shoes, the money.
- [x] The branch builds.

**For the user to confirm in the emulator**, from a new game:

- [x] The party menu offers Fly, and the town map shows every destination as selectable.
- [x] Flying to Castelia City works.
- [x] Surf starts from the party menu or by facing water.

## Comments

**2026-11-30, agent.** Built on `bce-02`. All 24 arrival flags are set. Unity Tower was still hidden on a new
game (below), so the "All 24" box first stayed open. The user then decided to show it on every save, which is now
done, and the box is ticked.

- `res/field/scripts/global_new_game.s`: `NewGame_Global_GauntletStartingState` now calls two new routines after the
  three `PokemonPartyAdd`s, before the Running Shoes. Each has a comment that marks it as a placeholder and names what
  replaces it.
- **The moves.** `NewGame_Global_GauntletFieldMoves` teaches them with `PokemonPartyLearnMove PARTY_INDEX, SLOT,
  MOVE`. A slot of 0 to 3 sets that move slot with the move's full PP. At level 5 each starter knows two moves
  (Snivy Tackle and Leer, Tepig Tackle and Tail Whip, Oshawott Tackle and Tail Whip), so the field moves go in the
  free third and fourth slots and the starters keep their own moves.
  - Snivy (party 0): Fly, Dive.
  - Tepig (party 1): Strength.
  - Oshawott (party 2): Surf, Waterfall.

  None of them can learn Fly, and Snivy can't learn Dive either. That doesn't matter: the party menu and the field
  only check that a party Pokémon knows the move (`event_hm_event.c`'s checks test the zone and the tile, not a badge
  or whether the species can learn it).
- **The Fly destinations.** The town map can fly to a place when its `arrival_flag` is set and `fly` is true
  (`TownMapPlace_Init`). Of the 85 places in `res/town_map/`, 25 have `fly: true`, with 24 distinct flags: Black City
  and White Forest share `EVENT_FLAG_ARRIVED_BLACK_CITY_WHITE_FOREST`, and the town map shows only one of them, by the
  save's city. `NewGame_Global_GauntletFlyDestinations` sets all 24 by name:
  `EVENT_FLAG_ARRIVED_` + ASPERTIA_CITY, FLOCCESY_TOWN, VIRBANK_CITY, POKESTAR_STUDIOS, CASTELIA_CITY, JOIN_AVENUE,
  NIMBASA_CITY, DRIFTVEIL_CITY, PWT, MISTRALTON_CITY, LENTIMAS_TOWN, UNDELLA_TOWN, LACUNOSA_TOWN, OPELUCID_CITY,
  HUMILAU_CITY, ICIRRUS_CITY, BLACK_CITY_WHITE_FOREST, VICTORY_ROAD, POKEMON_LEAGUE, NUVEMA_TOWN, ACCUMULA_TOWN,
  STRIATON_CITY, NACRENE_CITY, UNITY_TOWER.
- **How each flag was found.** Each place's flag is its `arrival_flag` in `res/town_map/<place>.json`. Which ones the
  engine sets comes from `RESPAWN_ZONE_INFO` (`src/field/encounter/encounter_respawn_zone.c`): `SetTeleportZoneDiscover`
  sets an entry's `discoveryFlagId` when the player arrives in its main zone, if `discoverOnVisit` is set. That bit is
  clear for Castelia City, Driftveil City, Opelucid City, Lacunosa Town, Virbank City and Victory Road (and the Abyssal
  Ruins, which can't be flown to). Those are the six that only scripts set, which matches the ticket.
- **Unity Tower can't be chosen.** Its place has `"shown_by": "TOWNMAP_FLAG_UNITY_TOWER_VISITED"`. `TownMap_CheckFlag`
  answers that one with `UnityTower_GetCountryCountForPlayer(...) >= 1`, which counts countries met over Wi-Fi, and
  that count is 0 on a new save. A hidden place can't be hit (`TownMapPlace_IsHit`, `TownMapPlace_GetDistance`), so
  it can't be flown to even with its arrival flag set. No flag fixes this. The spec's open question about Unity
  Tower's floors depends on the same survey data.
- **The user's decision, 2026-11-30: drop the condition.** `res/town_map/unity_tower.json`'s `shown_by` is now `null`,
  so Unity Tower is on the town map and can be flown to on every save, as a Gauntlet change. The place files are JSON
  whose schema allows no extra field, so the file can't carry a comment. The decision is recorded here, in the commit
  message and in the new-game script's comment. Two other readers of that field change with it: the Pokédex's
  habitat map no longer treats Unity Tower as a place it may hide, and a beacon from Unity Tower now gets a marker in
  the beacon details. Unity Tower's elevator floors are not touched; they are the spec's open question.
- **Other readers of the arrival flags.** The Pokédex's habitat lists read some of them. Vanilla scripts of the six
  script-set cities test theirs (`castelia_city.s`, `virbank_city.s`, `victory_road.s` and others), and those scripts
  go out of play with the blank canvas.
- **Tests.** `tools/gauntlet/test_new_game_start.py` decodes the built `global_new_game.bin` from
  `NewGame_Global_Start`, following its calls, and reads the built town map archive (`build/b2_us/files/a/0/8/5`).
  It checks that the five moves go to the starters' free slots, and that every place the built town map marks for
  Fly (24 distinct flags) has its arrival flag set and is shown: no `shown_by`, or one the script sets. It also
  checks that the starters, their level, the money and the Running Shoes are unchanged. It failed before the change
  on the moves and the flags, and on Unity Tower's `shown_by` alone before the user's decision was applied. It
  passes after (`.venv/bin/python -m unittest tools.gauntlet.test_new_game_start`). It skips without a build.
- **The build.** `python3 configure.py && ninja` builds `build/pokeblack2_us.nds` with no warnings, and the stage
  check passes. No C changed.

**2026-12-01, user.** Confirmed in the emulator: every check above holds.
