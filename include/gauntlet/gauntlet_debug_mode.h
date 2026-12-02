#ifndef POKEBW2_GAUNTLET_GAUNTLET_DEBUG_MODE_H
#define POKEBW2_GAUNTLET_GAUNTLET_DEBUG_MODE_H

#include "types.h"
#include "system/game/game_data.h"
#include "system/save_data/save_data_save_control.h"
#include "system/zone/zone_data.h"

// Debug mode, the designer's way of starting a game on the Debug island (gauntlet_debug_mode.c)

// Marks the save that a new game is filling as a Debug mode game, once and for good
void GauntletDebugMode_Start(SaveControl *save);

// Whether the game is a Debug mode game
BOOL GauntletDebugMode_IsOn(void);
// The script that sets up a new game on its first field: a Debug mode game's own, or the new game's
u16 GauntletDebugMode_NewGameSetupScript(void);
// Where a new game starts: on the Debug island for a Debug mode game, in the player's bedroom otherwise
void GauntletDebugMode_LoadNewGameSpawn(ZoneSpawnInfo *spawn);
// Gives a Debug mode game, as it starts, the debug party: a Pokémon of each of Debug mode's six sets, in their order,
// Flygon knowing Fly in place of Fire Punch. A normal game gets nothing
void GauntletDebugMode_GiveNewGameParty(GameData *gameData);

#endif // POKEBW2_GAUNTLET_GAUNTLET_DEBUG_MODE_H
