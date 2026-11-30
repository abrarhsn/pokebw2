# 04: Stage 1 is declared and the stage check reports on it

**What to build:** A stage is declared as data: its name, the zones it is made of, and its exit (the zone and warp
that leave it). Stage 1 is declared as Aspertia: the city, its eight interiors, the Pokémon Center, the gym and the
gate, with the gate's door to Route 19 as its exit. A check tool reads the stage definitions and the game's source
data and reports, by zone and reason, everything in a stage that is not a blank canvas. Run by hand on Stage 1 it
lists what is still vanilla, which is the to-do list for tickets 06 to 08 and tells them when they are done.

The check is not part of the build yet, since Stage 1 would fail it. Ticket 09 adds it.

The definition holds only what the blank canvas needs. Required trainers, the boss and the entrance belong to the
stage loop's own spec.

**Blocked by:** 01.

**Status:** resolved

- [x] A stage definition exists as data, with a name, zones and an exit, and Stage 1 is declared with its twelve zones
      and its exit.
- [x] The check fails, naming the zone and the reason, when a zone's header names a script file or text bank that is
      not Gauntlet's.
- [x] The check fails when one of a zone's events names a script that is neither an entry of the zone's Gauntlet
      script file nor an allowed global script.
- [x] The check fails when one of a zone's warps leads outside the stage and is not the stage's exit.
- [x] The check fails when a zone is listed in two stages.
- [x] The allowed global scripts are an explicit list, starting with what the Pokémon Center's nurse and PC need.
- [x] The tool has tests on small made-up stages: one that passes, and one for each way of failing. They sit beside
      the tool and run as the repository's other tool tests do.
- [x] Run by hand on Stage 1, the check lists what is still vanilla in each of its zones.

## Comments

**2026-11-30, agent.** Built on `gauntlet`.

- **The stage definition** is `res/gauntlet/stages/aspertia.json`, described by `stage.schema.json` beside it: the
  name, the twelve zones, and the exit as a zone and a warp number, `ZONE_ASPERTIA_GATE`'s warp 1 (its index in the
  gate's `warps`, the number other zones' warps use), which leads to Route 19. The file is named after the stage, not
  its number: the order of the stages belongs to the stage loop.
- **The allowed global scripts** are `res/gauntlet/global_scripts.json`, each with what it is kept for:
  `PokemonCenter_Global_Nurse`, the nurse's NPC script, and `PcAccess_Global_UsePc`, the PC's. No event runs the PC's:
  the engine starts it from the PC's map tile (`SCRID_PC`, `field/map/map_event.c`), so ticket 07 has no event to keep
  for the PC. The check also fails when an allowed script is no entry of a `global_*.s` file, so a typo in the list
  cannot pass.
- **The check** is `tools/gauntlet/stage_check.py`, its tests `tools/gauntlet/test_stage_check.py`
  (`.venv/bin/python -m unittest tools.gauntlet.test_stage_check`), on a made-up three-zone stage built in a temporary
  tree. A zone's header must name its own Gauntlet files, `SCRIPTS_GAUNTLET_<ZONE>` and `SCRIPT_TEXT_GAUNTLET_<ZONE>`,
  not merely some Gauntlet file. An event's script must be an entry of the zone's own `gauntlet_<zone>.s` or on the
  allowed list; a trainer's battle script and a script by bare number fail, and 0 (no script) passes. Background
  events, NPCs, triggers and every map script, conditional ones included, are checked. It also fails on a zone with no
  header and on an exit that is not one of the stage's zones' warps or that leads back into the stage. It reads the
  tree at `--root`, the repository by default, and exits with 1 when it lists anything. It is not in the build, and
  `docs/scripts.md` says how to run it.

Run by hand on Stage 1, it passes the gate and lists 136 problems in the other eleven zones, each of which still has
its vanilla script file and text bank in its header:

| Zone | Events running a vanilla script |
| --- | --- |
| `ZONE_ASPERTIA_CITY` | 33 |
| `ZONE_ASPERTIA_CITY_2` | 21 |
| `ZONE_ASPERTIA_CITY_3` | 2 |
| `ZONE_ASPERTIA_CITY_4` | 4 |
| `ZONE_ASPERTIA_CITY_5` | 2 |
| `ZONE_ASPERTIA_CITY_6` | 2 |
| `ZONE_ASPERTIA_CITY_7` | 3 |
| `ZONE_ASPERTIA_CITY_8` | 2 |
| `ZONE_ASPERTIA_CITY_9` | 17 |
| `ZONE_ASPERTIA_CITY_POKEMON_CENTER` | 21 |
| `ZONE_ASPERTIA_CITY_GYM` | 7 |

No warp leaves the stage except the exit. The check sees only warps: the border with Route 19 on foot (the spec's
Further Notes) is not a warp, and stays for ticket 06 or 09 to look at.
