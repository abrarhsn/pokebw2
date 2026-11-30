# 08: The eight interiors and the gym are blank canvases

**What to build:** The remaining nine zones of Stage 1, Aspertia's eight interiors and its gym, are empty rooms with
working doors. Each can be entered and left, and holds no NPC, sign, trigger, item or map script. None of them has
anything to keep. The gym's trainers and leader go too: the gym stays empty until its required trainers and boss are
designed.

The same mechanical change nine times, with the command of ticket 05.

**Blocked by:** 05.

**Status:** resolved

- [x] Each of the nine zones is disconnected: its header names its Gauntlet script file and text bank, and its vanilla
      ones are unchanged.
- [x] Each zone's events hold only its warps.
- [x] No zone's map script table starts anything.
- [x] Every warp of the nine zones still leads to a zone of Stage 1.
- [x] The stage check of ticket 04, where it exists, reports nothing for these zones.
- [x] The branch builds.

**For the user to confirm in the emulator:**

- [x] Each of the eight interiors can be reached, entered and left by the door it was entered by.
- [x] The gym can be entered and left.
- [x] All nine are empty, and walking around in them starts nothing.

## Comments

**2026-11-30, agent.** Built on `gauntlet` with one run of `tools/gauntlet/disconnect_zone.py` on the nine zones. Each
header now names `SCRIPTS_GAUNTLET_<ZONE>` and `SCRIPT_TEXT_GAUNTLET_<ZONE>`, the files ticket 03 reserved, which stay
empty; their map script files (`init_gauntlet_<zone>.s`) hold only `MapScriptsEnd`. No vanilla script file or text
bank changed. The stage check now passes the whole stage ("Every stage is a blank canvas"), and the ROM builds. Dumped
back from the built archive, each zone's events hold only its warps and no background event, NPC, trigger or map
script.

| Zone | What it is | Removed | Warps kept |
| --- | --- | --- | --- |
| `ZONE_ASPERTIA_CITY_2` | the player's house | 9 background events, 7 NPCs (Mom, Bianca, the trophies, two passersby), 2 triggers, 3 map scripts | city 1 |
| `ZONE_ASPERTIA_CITY_3` | house, ground floor | 2 NPCs | city 3, zone 4 |
| `ZONE_ASPERTIA_CITY_4` | its upstairs | 1 background event (the region map), 2 NPCs, 1 map script | zone 3 |
| `ZONE_ASPERTIA_CITY_5` | house, ground floor | 2 NPCs | city 2, zone 6 |
| `ZONE_ASPERTIA_CITY_6` | its upstairs | 2 NPCs | zone 5 |
| `ZONE_ASPERTIA_CITY_7` | house, ground floor | 3 NPCs | city 6, zone 8 |
| `ZONE_ASPERTIA_CITY_8` | its upstairs | 2 NPCs | zone 7 |
| `ZONE_ASPERTIA_CITY_9` | the gym's entrance hall | 11 background events (blackboards, gym signs), 6 NPCs (gym guide included) | city 4, gym |
| `ZONE_ASPERTIA_CITY_GYM` | the gym | 4 NPCs (Cheren, Pedro, Serena, the gym guide), 3 map scripts | zone 9 |

The city's warps 1, 2, 3, 4 and 6 lead to zones 2, 5, 3, 9 and 7, the ones each of those zones returns to, so every
door leads back where it came from. The stairs pair the same way (3 and 4, 5 and 6, 7 and 8, 9 and the gym).

**Nothing in C starts these zones' scripts by number.** No C file names any of the nine zones, none has a gimmick, and
ticket 06's list of calls that start a zone's own script by number has none for them. The only other data that names
them is the Xtransceiver's (`res/local_tvt/`), which uses zone 2 and the gym as the background of a call, not as
events, and the lens flare that plays on leaving zone 9. Neither runs a script.

**Still in the maps: furniture tiles, a PC and TVs.** As in ticket 07, the maps' tiles start global scripts when the
player faces them and presses A (`SPECIAL_TILE_SCRIPTS`, `field/map/map_event.c`). The maps stay unchanged (the spec's
"Changes to maps" under Out of Scope), and the stage check does not see tiles. Counted from each map's
`terrain_0.csv` (zones 5 and 7 share zone 3's map, and zone 8 shares zone 6's):

| Map | Used by | Tiles |
| --- | --- | --- |
| `aspertia_city_2_m_swanhh01` | zone 2 | PC 3, TV 2, bookcases 5, trash cans 2 |
| `aspertia_city_3_m_buill08` | zones 3, 5, 7 | bookcases 4, shelves 2, trash can 1 |
| `aspertia_city_4_m_swanrh01` | zone 4 | TV 3, bookcases 2 |
| `aspertia_city_6_m_buill07` | zones 6, 8 | TV 3, bookcases 5, shelves 4 |
| `aspertia_city_9_m_gym0101` | zone 9 | bookcases 5 |
| `aspertia_city_gym_m_gym0102` | the gym | none |

The bookcases, shelves and trash cans show one generic line, which the user kept in the Pokémon Center. Two are new
here, and are for the user to decide:

- **The player's house has a working PC.** Its tiles start `SCRID_PC`, `PcAccess_Global_UsePc`, the same script as the
  Pokémon Center's PC, which the stage check allows. So the boxes can be used at home too. Where team changes are
  allowed is a design question (user story 9).
- **The TVs** (zones 2, 4, 6 and 8) start `Television_Global_ChooseChannel` (`global_television.s`): a channel menu
  that shows vanilla programs and commercials and records the activity for Join Avenue. Nothing starts it by walking.

**2026-11-30, user.** Confirmed in the emulator, on the ROM of `a1284584a2`, that everything works as intended: each
interior and its upstairs can be entered and left by the door it was entered by, the gym can be entered through zone 9
and left, and all nine are empty with nothing starting on walking. Decided: simple one-off interactions in the maps,
such as furniture lines, the TVs and the house's PC, stay as they are and are not to be changed.
