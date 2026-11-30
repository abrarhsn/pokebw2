# 07: The Pokémon Center is a blank canvas with a working nurse and PC

**What to build:** Aspertia's Pokémon Center keeps the two things every city stage needs and nothing else. The nurse
heals the party and the PC works, both declared again in the zone's Gauntlet files. The mart clerks are gone, since
healing items are not part of Gauntlet, and so is every other NPC, the vanilla tutorial and the Medal Rally's
characters.

Whether the nurse and the PC are global scripts or entries of the Pokémon Center's own vanilla script file is not
known yet, and it decides what the Gauntlet file must hold. The Pokémon Centers also load a script plugin for the
Medal Rally.

**Blocked by:** 05.

**Status:** resolved

- [x] The zone is disconnected: its header names its Gauntlet script file and text bank, and its vanilla ones are
      unchanged.
- [x] Its events hold only its warps, the nurse and the PC.
- [x] The nurse and the PC work from the Gauntlet files or from global scripts on the stage check's allowed list.
- [x] How the nurse and the PC are started in vanilla is written in this ticket's comments.
- [x] Its map script table starts nothing, including the vanilla tutorial.
- [x] The stage check of ticket 04, where it exists, reports nothing for this zone.
- [x] The branch builds.

**For the user to confirm in the emulator:**

- [x] The Pokémon Center can be entered and left.
- [x] Talking to the nurse plays the healing through to its end.
- [x] The PC opens, and a Pokémon can be deposited and withdrawn.
- [x] Nobody else is inside, and walking around starts nothing.

## Comments

**2026-11-30, agent.** Built on `gauntlet` with `tools/gauntlet/disconnect_zone.py ZONE_ASPERTIA_CITY_POKEMON_CENTER`,
then the nurse put back by hand. The header names `SCRIPTS_GAUNTLET_ASPERTIA_CITY_POKEMON_CENTER` and
`SCRIPT_TEXT_GAUNTLET_ASPERTIA_CITY_POKEMON_CENTER`, the files ticket 03 reserved, which stay empty.
`aspertia_city_pokemon_center.s` and its text bank are unchanged. The events keep the one warp, to Aspertia City's
warp 5, and the nurse. The stage check no longer lists the zone, and the ROM builds. Dumped back from the built archive,
the zone's events hold one NPC, the nurse with `PokemonCenter_Global_Nurse`, one warp, and no background event,
trigger or map script.

**How the nurse and the PC are started in vanilla.** Both are global scripts. The zone's own script file has neither.

- **The nurse** is an NPC of the events (vanilla id 6, `OBJ_CODE_POKEMON_CENTER_NURSE` at x 7, z 10, facing down) whose
  script is `PokemonCenter_Global_Nurse`, global script 2100 in `global_pokemon_center.s`. Global scripts bring their
  own text bank (`SCRIPT_TEXT_GLOBAL_POKEMON_CENTER`, from `GLOBAL_SCRIPT_TABLE` in `script_system.c`), so the zone's
  text bank does not matter. The script moves only the actor talked to (work `0x8011`) and the player (255), never an
  id, so the NPC is now id 0. The healing is `PokecenPlayHealingSequence`, a core command, not a plugin's. The player
  talks to her across the reception counter (tile class `TILE_CLASS_RECEPTION_COUNTER`), which is in the map.
- **The PC** has no event. Its tile in the map model (`black_city_pokemon_center_m_pc01_00_00`, one tile of class
  `TILE_CLASS_PC`) starts `SCRID_PC` (0x276a, `PcAccess_Global_UsePc`) when the player faces it upward and presses A
  (`SPECIAL_TILE_SCRIPTS`, `field/map/map_event.c`). The map is unchanged, so the PC still works.
- **The zone's own vanilla file** holds the two mart clerks (`AspertiaCityPokemonCenter_Npc_NurseCounterRight` and
  `_Left`, which call `Shop_Global_ClerkMenu`), Bianca's tutorial, the nature and advice NPCs, and a map script that
  moves the breeder.
- **The Medal Rally's plugin (13, `POKEMON_CENTER_SCRIPT_COMMANDS` in overlay 65).** It is picked by zone number, not
  by script file: zone 435 is in the plugin's list in `script_plugin.c`, and `map.c` loads it on every map load. So it is still loaded here. Its commands (medals,
  match state, Battle Points) are run only by scripts, and the nurse runs none of them. It is left alone, since
  removing it means changing C and loading it does no harm.
- **The tutorial** is not a map script. Aspertia City's Bianca scene reserves `AspertiaCityPokemonCenter_Event_BiancaTutorial`
  (`RTReserveScript`) and then warps the player in. Ticket 06 disconnected that scene, so nothing reserves it now.

**Removed:** the three Geonet background events; eleven NPCs (Mr. Medal, the Wireless Club clerk, the Wi-Fi Club and
Global Terminal receptionists, the two mart clerks, the Mystery Gift delivery man, Bianca, the nature and advice NPCs,
the breeder); and the eight map scripts (two each for the Medal Rally, Mystery Gift and the Memory Link, the breeder's,
and an empty table of conditional ones). The Global Terminal's and the Wi-Fi Club's scripts are the only callers of
`PokemonCenter_Global_EnterAnimation` and `_EndEnter`, so those cannot run either.

**Still in the map: furniture tiles.** Like the PC, the map has two bookcase tiles (`TILE_CLASS_BOOKCASE_C`) and four
shelf tiles (`TILE_CLASS_ASSORTMENT_A`). When the player faces one and presses A, it shows a generic line from
`global_furniture.s` ("It's chock full of Pokémon books and photo collections.", "The shelves are jammed with vibrant
Pokémon goods."). Walking past them does nothing. They are part of the map, not events. The spec leaves maps unchanged
(user story 25, and "Changes to maps" under Out of Scope) and the stage check does not see them, so they stay
unless the user decides otherwise.

**2026-11-30, user.** Confirmed in the emulator, on the ROM of `afc8ff1722`, that the Pokémon Center works: it can be
entered and left, the nurse heals the party, the PC works, and nobody else is inside. The other interiors' vanilla NPCs
are ticket 08's. Decided: the furniture tiles' lines stay, and so does the Medal Rally's plugin.
