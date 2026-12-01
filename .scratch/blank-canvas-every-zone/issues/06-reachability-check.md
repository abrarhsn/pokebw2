# 06: The reachability check lists what can't be reached

**What to build:** A tool answers "which zones can the player not reach?" from the source data, so that "no area out
of reach" is checked by a program and not by walking 615 zones. It builds the graph of zones from:

- each zone's warps;
- the borders between zones that share a map matrix, which the engine crosses without a warp;
- the map changes in Gauntlet's scripts, and in the kept global scripts (the elevators' floor tables, the grottoes'
  way in and out);
- the Fly destinations.

It starts where a new game starts and lists every zone it cannot reach that is not on the out-of-reach list. That
list is new data beside the stages: the zones meant to stay unreachable, each with its reason, as the spec gives them
(activity rooms, flashback and cutscene rooms, the 61 unused zones). A zone on the list that turns out to be
reachable is reported too, so the list stays true.

The check works on zones, not tiles, so it can overstate what is reachable. The tile-level flood fill stays a tool
for a stage's own border check.

In this ticket the tool is run by hand. Its report is the list of what the travel tickets must reconnect. Ticket 17
puts it in the build once it passes.

**Blocked by:** 04.

**Status:** ready-for-agent

- [x] The out-of-reach list exists with a schema, and every zone on it has a reason.
- [x] On made-up trees, the tool reaches a zone by a warp, by a matrix border, by a Gauntlet script's map change and
      by Fly, each tested alone.
- [x] A zone reached by nothing is reported, and the same zone on the out-of-reach list is not.
- [x] A zone on the out-of-reach list that can be reached is reported.
- [x] The tool prints the unreachable zones grouped by place, and exits with 1 when there are any.
- [x] Its report on the real tree is pasted in this ticket's comments, with each group matched to the travel ticket
      that will reconnect it, or raised with the user if no ticket covers it.
- [x] The tools' tests pass.

## Comments

Built on 2026-12-01, branch `bce-06`.

**What was built.** `tools/gauntlet/reachability_check.py`, its tests `tools/gauntlet/test_reachability_check.py` (19,
on made-up trees: a zone reached by a warp, a border, a Gauntlet script's map change, Fly, an elevator set, a grotto
entrance and way out, Dive and the engine-fixed commands, each alone; a zone reached by nothing; the list; the report
and `--why`; `--from` and `--no-fly`), the out-of-reach list `res/gauntlet/out_of_reach.json` with its schema, and a
section of `docs/stages.md`. Not in the build: ticket 17 adds it.

- **Elevators.** The floor tables are raw bytes in `global_elevator.s`, partly disassembled as commands, so the check
  does not read them: it links the zones whose panels run the same set's scripts. Read back from the built
  `global_elevator.bin`, all 22 tables list exactly those zones.
- **Grottoes.** The way out returns to the entrance the player came in by; the check takes it as any zone with an
  entrance, so that `--from ZONE_HIDDEN_GROTTO` shows the way out once ticket 14 writes it.
- **Fly** reaches each town map place marked for Fly whose arrival flag `global_new_game.s` sets and that no unset flag
  hides, from any zone whose header has `fly_from`. White Forest's place is skipped: Black 2 shows Black City's
  (`town_map.c`). Join Avenue's flies to Route 4.
- **Dive** goes from Undella Bay to Abyssal Ruins 1 to 4 (`UNDELLA_BAY_DIVE_WARPS`), with no event, as the engine starts
  the prompt.
- The new game starts in `ZONE_ASPERTIA_CITY` (`LoadAspertiaCitySpawnInfo`).

**The out-of-reach list** (132 zones, 12 groups, each with its reason; 136 zones and 13 groups since the user's
decision 1 below):

- Activity rooms (30): Battle Subway cars (2), Black Tower floors 2 to 6, White Treehollow floors 2 to 6, the Musical's
  stage and backstage (2), the Royal Unova, the Entralink and the Entree Forest (10), the Union Room and its two
  colosseums, the Hall of Fame (`POKEMON_LEAGUE_10`).
- Flashback and cutscene rooms (7): `CHARGESTONE_CAVE_5`, `DRIFTVEIL_CITY_17`, `FLOCCESY_TOWN_5`, `NACRENE_CITY_11`,
  `OPELUCID_CITY_12`, `STRIATON_CITY_10`, `UNDELLA_TOWN_5`, each led to only by a story script's `MapChangeCore`
  (the Memory Link's flashbacks and the story's scenes).
- Unused (96), defined as the zones that vanilla's own data never leads to: the graph run with every vanilla script's
  map changes, every Fly place, Dive and the engine's commands reaches all but 120 zones, and 24 of those are the
  activity rooms the engine enters from C. The 96 are 67 zones whose map is the placeholder one-room house
  (`MAP_MATRIX_BLACK_CITY_3`: Victory Road 3 to 15, Relic Castle 3 to 31 but six, Route 10's nine sub-zones, N's
  Castle and its ten gates, Challengers Cave, the Trial Chamber, Black City 3 and 4, Lostlorn Forest 2, Nimbasa Gate,
  Opelucid Gate Gate, Undella Town 4 and Village Bridge 8); 28 zones of the
  overworld's second grid of zones (`overworld_2.json`, the overworld's maps under other zone ids, which no warp
  enters) and the gates warped to only from them; and `POKEMON_LEAGUE_4`, a second zone of the champion's side's map.

**The report on the real tree** (`.venv/bin/python tools/gauntlet/reachability_check.py`, exit 1), before the user's
decisions; the report after them is at the end:

```
Out of reach from ZONE_ASPERTIA_CITY, by place:
PLACE_ABYSSAL_RUINS:
    ZONE_ABYSSAL_RUINS_6
    ZONE_ABYSSAL_RUINS_7
    ZONE_ABYSSAL_RUINS_8
PLACE_ANVILLE_TOWN:
    ZONE_ANVILLE_TOWN
    ZONE_ANVILLE_TOWN_2
    ZONE_ANVILLE_TOWN_3
    ZONE_ANVILLE_TOWN_4
PLACE_CASTELIA_CITY:
    ZONE_CASTELIA_CITY_GYM_2
PLACE_DRIFTVEIL_CITY:
    ZONE_DRIFTVEIL_CITY_GYM
PLACE_ICEBERG_CHAMBER:
    ZONE_ICEBERG_CHAMBER
PLACE_IRON_CHAMBER:
    ZONE_IRON_CHAMBER
PLACE_LIBERTY_GARDEN:
    ZONE_LIBERTY_GARDEN
    ZONE_LIBERTY_GARDEN_2
    ZONE_LIBERTY_GARDEN_3
PLACE_NATURE_PRESERVE:
    ZONE_NATURE_PRESERVE
PLACE_NIMBASA_CITY:
    ZONE_NIMBASA_CITY_10
    ZONE_NIMBASA_CITY_11
    ZONE_NIMBASA_CITY_5
    ZONE_NIMBASA_CITY_6
    ZONE_NIMBASA_CITY_7
PLACE_PLASMA_FRIGATE:
    ZONE_PLASMA_FRIGATE_10
    ZONE_PLASMA_FRIGATE_13
    ZONE_PLASMA_FRIGATE_4
PLACE_POKEMON_LEAGUE:
    ZONE_POKEMON_LEAGUE_3
    ZONE_POKEMON_LEAGUE_9
PLACE_ROCK_PEAK_CHAMBER:
    ZONE_ROCK_PEAK_CHAMBER
PLACE_UNDERGROUND_RUINS:
    ZONE_UNDERGROUND_RUINS_2
    ZONE_UNDERGROUND_RUINS_3
PLACE_UNITY_TOWER:
    ZONE_UNITY_TOWER_3
PLACE_WHITE_FOREST:
    ZONE_WHITE_FOREST
    ZONE_WHITE_FOREST_2
    ZONE_WHITE_FOREST_POKEMON_CENTER
PLACE_WHITE_TREEHOLLOW:
    ZONE_WHITE_TREEHOLLOW
33 zones out of reach in 16 places, 0 listed but reached, 0 map changes not read
```

**Each group, matched to its ticket:**

| Place | Zones | Ticket |
| --- | --- | --- |
| Abyssal Ruins | 6, 7, 8 | 15 (the stairs) |
| Anville Town | Anville Town, 2, 3, 4 | 09 |
| Castelia City | `CASTELIA_CITY_GYM_2` | 11 |
| Driftveil City | `DRIFTVEIL_CITY_GYM` | 12 |
| Liberty Garden | 1, 2, 3 | 08 |
| Nature Preserve | Nature Preserve | 08 |
| Unity Tower | `UNITY_TOWER_3` | 08 (the tower's elevator) |
| Nimbasa City | 5, 6, 7, 10, 11 (the stadium rooms) | 16 |
| Underground Ruins, Iceberg, Iron and Rock Peak Chambers | Underground Ruins 2, 3, the three chambers | 16 |
| Plasma Frigate | 4, 10, 13 | 14 |
| Pokémon League | 3, 9 (the champion's side and room) | 10 (the statue lift) |
| White Forest, White Treehollow | White Forest, 2, its Pokémon Center, White Treehollow | **none: listed (decision 1)** |

Fly hides the trips of tickets 07 (the ferry), 09 (Gear Station's way out), 10 (the walk from Victory Road) and 14
(the grotto's way out, Clay Tunnel's carts, Relic Castle's quicksand): their zones are already reached, by Fly or by
plain warps. Those tickets check their trip with `--from` and `--no-fly`. Ticket 13's mechanisms are inside one zone
each, which a zone-level check cannot see.

**Raised with the user** (decided on 2026-12-01, below):

1. **White Forest** (`WHITE_FOREST`, `WHITE_FOREST_2`, `WHITE_FOREST_POKEMON_CENTER`, `WHITE_TREEHOLLOW`) is White
   2's town, and no ticket covers it. In Black 2 its town map place is replaced by Black City's and nothing else leads
   there, as in vanilla Black 2. It fits none of the spec's three groups. Recommendation: add a group to the list,
   "White 2's town, which Black 2 shows as Black City", since the spec leaves White 2 out of scope.
2. **96 unused zones, not 61.** The spec's count has no recorded method, and the check's criterion (vanilla's own
   data never leads there) gives 96. The 28 zones of `overworld_2` are the likeliest difference. Recommendation:
   keep the 96, since each is unreachable in vanilla Black 2 too.
3. **The PWT's arena and Pokéstar Studios' film sets** are in the spec's activity rooms, but plain warps lead to
   the PWT's and Pokéstar Studios' rooms (`PWT_2`, `PWT_3`, `POKESTAR_STUDIOS_2` to `_5`; which of them are the arena
   and the sets was not traced), so they are reachable, empty rooms and cannot go on the list. Recommendation: leave
   them reachable; the spec's "lobbies and buildings around those rooms stay walkable" covers them in spirit.

**The user's decisions, 2026-12-01.** The user took all three recommendations. Ticket 17 corrects the spec's notes
to match.

1. **White Forest's four zones go on the out-of-reach list,** in a new group: "White 2's town, which Black 2 shows as
   Black City". Done: `res/gauntlet/out_of_reach.json` now has 136 zones in 13 groups.
2. **All 96 unused zones stay on the list.** The spec's "61 unused zones" is to read 96, defined as the zones that
   vanilla's own data never leads to.
3. **The PWT's arena and Pokéstar Studios' film sets stay reachable,** as empty rooms, and off the list. The spec's
   activity rooms are to leave them out.

**The report after the decisions** (exit 1, every group a travel ticket's):

```
Out of reach from ZONE_ASPERTIA_CITY, by place:
PLACE_ABYSSAL_RUINS:
    ZONE_ABYSSAL_RUINS_6
    ZONE_ABYSSAL_RUINS_7
    ZONE_ABYSSAL_RUINS_8
PLACE_ANVILLE_TOWN:
    ZONE_ANVILLE_TOWN
    ZONE_ANVILLE_TOWN_2
    ZONE_ANVILLE_TOWN_3
    ZONE_ANVILLE_TOWN_4
PLACE_CASTELIA_CITY:
    ZONE_CASTELIA_CITY_GYM_2
PLACE_DRIFTVEIL_CITY:
    ZONE_DRIFTVEIL_CITY_GYM
PLACE_ICEBERG_CHAMBER:
    ZONE_ICEBERG_CHAMBER
PLACE_IRON_CHAMBER:
    ZONE_IRON_CHAMBER
PLACE_LIBERTY_GARDEN:
    ZONE_LIBERTY_GARDEN
    ZONE_LIBERTY_GARDEN_2
    ZONE_LIBERTY_GARDEN_3
PLACE_NATURE_PRESERVE:
    ZONE_NATURE_PRESERVE
PLACE_NIMBASA_CITY:
    ZONE_NIMBASA_CITY_10
    ZONE_NIMBASA_CITY_11
    ZONE_NIMBASA_CITY_5
    ZONE_NIMBASA_CITY_6
    ZONE_NIMBASA_CITY_7
PLACE_PLASMA_FRIGATE:
    ZONE_PLASMA_FRIGATE_10
    ZONE_PLASMA_FRIGATE_13
    ZONE_PLASMA_FRIGATE_4
PLACE_POKEMON_LEAGUE:
    ZONE_POKEMON_LEAGUE_3
    ZONE_POKEMON_LEAGUE_9
PLACE_ROCK_PEAK_CHAMBER:
    ZONE_ROCK_PEAK_CHAMBER
PLACE_UNDERGROUND_RUINS:
    ZONE_UNDERGROUND_RUINS_2
    ZONE_UNDERGROUND_RUINS_3
PLACE_UNITY_TOWER:
    ZONE_UNITY_TOWER_3
29 zones out of reach in 14 places, 0 listed but reached, 0 map changes not read
```
